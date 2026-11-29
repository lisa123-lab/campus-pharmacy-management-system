
import sqlite3

from models.prescription_line import PrescriptionLine
from models.medicine import Medicine, OrdinaryMedicine, ControlledMedicine
from models.branch import Branch
from models.stock import Stock


class PharmacyService:

    def __init__(self, database):
        self.__database = database

    @property
    def database(self):
        return self.__database

    def register_medicine(self, medicine):

        if not isinstance(medicine, Medicine):
            raise TypeError("A valid Medicine object is required.")

        if isinstance(medicine, ControlledMedicine):
            medicine_type = "controlled"

        elif isinstance(medicine, OrdinaryMedicine):
            medicine_type = "ordinary"

        else:
            raise TypeError("Unsupported medicine type.")

        try:
            with self.__database.managed_connection() as connection:

                connection.execute("""
                    INSERT INTO medicines (
                        medicine_code,
                        name,
                        unit_price,
                        reorder_level,
                        medicine_type
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    medicine.medicine_code,
                    medicine.name,
                    medicine.unit_price,
                    medicine.reorder_level,
                    medicine_type
                ))

                connection.commit()

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Medicine registration failed. The medicine code may already exist."
            ) from error

        return True

    def register_branch(self, branch):

        if not isinstance(branch, Branch):
            raise TypeError("A valid Branch object is required.")

        try:
            with self.__database.managed_connection() as connection:

                connection.execute("""
                    INSERT INTO branches (
                        branch_id,
                        branch_name,
                        location
                    )
                    VALUES (?, ?, ?)
                """, (
                    branch.branch_id,
                    branch.branch_name,
                    branch.location
                ))

                connection.commit()

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Branch registration failed. The branch ID or name may already exist."
            ) from error

        return True


    def receive_stock(self, branch, medicine, quantity):

        if not isinstance(branch, Branch):
            raise TypeError("A valid Branch object is required.")

        if not isinstance(medicine, Medicine):
            raise TypeError("A valid Medicine object is required.")

        try:
            with self.__database.managed_connection() as connection:

                # Confirm that the branch exists.
                branch_record = connection.execute("""
                    SELECT branch_id
                    FROM branches
                    WHERE branch_id = ?
                """, (branch.branch_id,)).fetchone()

                if branch_record is None:
                    raise ValueError("The specified branch does not exist.")

                # Confirm that the medicine exists.
                medicine_record = connection.execute("""
                    SELECT medicine_code
                    FROM medicines
                    WHERE medicine_code = ?
                """, (medicine.medicine_code,)).fetchone()

                if medicine_record is None:
                    raise ValueError("The specified medicine does not exist.")

                # Retrieve the current stock quantity.
                stock_record = connection.execute("""
                    SELECT quantity
                    FROM stock
                    WHERE branch_id = ?
                    AND medicine_code = ?
                """, (
                    branch.branch_id,
                    medicine.medicine_code
                )).fetchone()

                current_quantity = (
                    stock_record["quantity"]
                    if stock_record is not None
                    else 0
                )

                # Create a Stock object using the current quantity.
                stock_item = Stock(
                    branch,
                    medicine,
                    current_quantity
                )

                # Let the Stock model calculate the new quantity.
                stock_item.receive_stock(quantity)

                # Save the updated quantity in SQLite.
                connection.execute("""
                    INSERT INTO stock (
                        branch_id,
                        medicine_code,
                        quantity
                    )
                    VALUES (?, ?, ?)

                    ON CONFLICT(branch_id, medicine_code)
                    DO UPDATE SET
                        quantity = excluded.quantity
                """, (
                    branch.branch_id,
                    medicine.medicine_code,
                    stock_item.quantity
                ))

                connection.commit()

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Stock could not be received because of a database constraint."
            ) from error

        return True

    def register_prescriber(self, prescriber_code, prescriber_label):

        if not isinstance(prescriber_code, str) or not prescriber_code.strip():
            raise ValueError("Prescriber code cannot be empty.")

        if not isinstance(prescriber_label, str) or not prescriber_label.strip():
            raise ValueError("Prescriber label cannot be empty.")

        try:
            with self.__database.managed_connection() as connection:

                connection.execute("""
                    INSERT INTO authorised_prescribers (
                        prescriber_code,
                        prescriber_label,
                        is_active
                    )
                    VALUES (?, ?, 1)
                """, (
                    prescriber_code.strip(),
                    prescriber_label.strip()
                ))

                connection.commit()

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Prescriber registration failed. The code may already exist."
            ) from error

        return True

    def set_prescriber_status(self, prescriber_code, is_active):

        if not isinstance(prescriber_code, str) or not prescriber_code.strip():
            raise ValueError("Prescriber code cannot be empty.")

        if not isinstance(is_active, bool):
            raise ValueError("Prescriber status must be True or False.")

        with self.__database.managed_connection() as connection:

            cursor = connection.execute("""
                UPDATE authorised_prescribers
                SET is_active = ?
                WHERE prescriber_code = ?
            """, (
                int(is_active),
                prescriber_code.strip()
            ))

            if cursor.rowcount == 0:
                raise ValueError("Prescriber code was not found.")

            connection.commit()

        return True

    def is_prescriber_authorised(self, prescriber_code):

        if not isinstance(prescriber_code, str) or not prescriber_code.strip():
            return False

        with self.__database.managed_connection() as connection:

            result = connection.execute("""
                SELECT is_active
                FROM authorised_prescribers
                WHERE prescriber_code = ?
            """, (prescriber_code.strip(),)).fetchone()

        return result is not None and result["is_active"] == 1

    def create_prescription(
        self,
        patient_identifier,
        branch,
        prescription_lines,
        prescriber_code=None
    ):

        if not isinstance(patient_identifier, str) or not patient_identifier.strip():
            raise ValueError("Patient identifier cannot be empty.")

        if not isinstance(branch, Branch):
            raise TypeError("A valid Branch object is required.")

        if not isinstance(prescription_lines, (list, tuple)) or not prescription_lines:
            raise ValueError("A prescription must contain at least one line.")

        if prescriber_code is not None:
            if not isinstance(prescriber_code, str) or not prescriber_code.strip():
                raise ValueError("Prescriber code must be valid text.")

            prescriber_code = prescriber_code.strip()

        # Validate the prescription lines before saving anything.
        medicine_codes = []

        for line in prescription_lines:

            if not isinstance(line, PrescriptionLine):
                raise TypeError("Every prescription line must be valid.")

            if not isinstance(line.medicine, Medicine):
                raise TypeError(
                    "Each prescription line must contain a valid medicine."
                )

            medicine_codes.append(line.medicine.medicine_code)

        if len(medicine_codes) != len(set(medicine_codes)):
            raise ValueError(
                "A medicine cannot appear twice on one prescription."
            )

        try:
            with self.__database.managed_connection() as connection:

                try:
                    connection.execute("BEGIN")

                    # Confirm that the branch exists.
                    branch_record = connection.execute("""
                        SELECT branch_id
                        FROM branches
                        WHERE branch_id = ?
                    """, (branch.branch_id,)).fetchone()

                    if branch_record is None:
                        raise ValueError("The specified branch does not exist.")

                    # Create the prescription.
                    cursor = connection.execute("""
                        INSERT INTO prescriptions (
                            patient_identifier,
                            branch_id,
                            prescriber_code,
                            status
                        )
                        VALUES (?, ?, ?, 'pending')
                    """, (
                        patient_identifier.strip(),
                        branch.branch_id,
                        prescriber_code
                    ))

                    prescription_id = cursor.lastrowid

                    # Save every medicine line.
                    for line in prescription_lines:

                        connection.execute("""
                            INSERT INTO prescription_lines (
                                prescription_id,
                                medicine_code,
                                quantity
                            )
                            VALUES (?, ?, ?)
                        """, (
                            prescription_id,
                            line.medicine.medicine_code,
                            line.quantity
                        ))

                    connection.commit()

                except Exception:
                    connection.rollback()
                    raise

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Prescription creation failed. Check that the medicines "
                "and prescriber code exist in the database."
            ) from error

        return prescription_id

    def dispense_prescription(self, prescription_id):

        if (
            isinstance(prescription_id, bool)
            or not isinstance(prescription_id, int)
            or prescription_id <= 0
        ):
            raise ValueError("A valid prescription ID is required.")

        with self.__database.managed_connection() as connection:

            try:
                # Start one database transaction.
                connection.execute("BEGIN")

                # Retrieve the prescription.

                prescription = connection.execute("""
                    SELECT
                        p.prescription_id,
                        p.branch_id,
                        p.prescriber_code,
                        p.status,
                        b.branch_name,
                        b.location
                    FROM prescriptions AS p
                    JOIN branches AS b
                        ON p.branch_id = b.branch_id
                    WHERE p.prescription_id = ?
                """, (prescription_id,)).fetchone()

                if prescription is None:
                    raise ValueError("Prescription was not found.")

                if prescription["status"] != "pending":
                    raise ValueError(
                        "Only pending prescriptions can be dispensed."
                    )

                # Retrieve all medicine lines and their types.
                lines = connection.execute("""
                    SELECT
                        pl.medicine_code,
                        pl.quantity,
                        m.name,
                        m.unit_price,
                        m.reorder_level,
                        m.medicine_type
                    FROM prescription_lines AS pl
                    JOIN medicines AS m
                        ON pl.medicine_code = m.medicine_code
                    WHERE pl.prescription_id = ?
                """, (prescription_id,)).fetchall()

                if not lines:
                    raise ValueError(
                        "An empty prescription cannot be dispensed."
                    )

                # Reconstruct medicine objects using their correct subclasses.
                medicine_objects = []

                for line in lines:

                    if line["medicine_type"] == "controlled":
                        medicine = ControlledMedicine(
                            line["medicine_code"],
                            line["name"],
                            line["unit_price"],
                            line["reorder_level"]
                        )

                    elif line["medicine_type"] == "ordinary":
                        medicine = OrdinaryMedicine(
                            line["medicine_code"],
                            line["name"],
                            line["unit_price"],
                            line["reorder_level"]
                        )

                    else:
                        raise ValueError("Unknown medicine type.")

                    medicine_objects.append(medicine)

                # Check authorisation using polymorphism.
                requires_authorisation = any(
                    medicine.requires_authorisation()
                    for medicine in medicine_objects
                )

                if requires_authorisation:

                    prescriber_code = prescription["prescriber_code"]

                    if not prescriber_code:
                        raise ValueError(
                            "A prescriber code is required for controlled medicines."
                        )

                    authorised = connection.execute("""
                        SELECT prescriber_code
                        FROM authorised_prescribers
                        WHERE prescriber_code = ?
                        AND is_active = 1
                    """, (prescriber_code,)).fetchone()

                    if authorised is None:
                        raise ValueError(
                            "The prescriber is not authorised to prescribe controlled medicines."
                        )


                # Verify and calculate stock deductions using Stock objects.
                stock_updates = []

                for line, medicine in zip(lines, medicine_objects):

                    stock_record = connection.execute("""
                        SELECT quantity
                        FROM stock
                        WHERE branch_id = ?
                        AND medicine_code = ?
                    """, (
                        prescription["branch_id"],
                        line["medicine_code"]
                    )).fetchone()

                    if stock_record is None:
                        raise ValueError(
                            f"Insufficient stock for medicine "
                            f"{line['medicine_code']}."
                        )

                    # Reconstruct the Stock object using stored quantity.
                    stock_item = Stock(
                        Branch(
                            prescription["branch_id"],
                            prescription["branch_name"],
                            prescription["location"]
                        ),
                        medicine,
                        stock_record["quantity"]
                    )
                    # Let the Stock model validate and calculate the deduction.
                    stock_item.remove_stock(line["quantity"])

                    stock_updates.append((
                        line["medicine_code"],
                        stock_item.quantity
                    ))

                # Save all calculated stock quantities.
                for medicine_code, new_quantity in stock_updates:

                    cursor = connection.execute("""
                        UPDATE stock
                        SET quantity = ?
                        WHERE branch_id = ?
                        AND medicine_code = ?
                    """, (
                        new_quantity,
                        prescription["branch_id"],
                        medicine_code
                    ))

                    if cursor.rowcount != 1:
                        raise ValueError(
                            f"Stock deduction failed for medicine "
                            f"{medicine_code}."
                        )


                # Change prescription status.
                cursor = connection.execute("""
                    UPDATE prescriptions
                    SET status = 'dispensed'
                    WHERE prescription_id = ?
                    AND status = 'pending'
                """, (prescription_id,))

                if cursor.rowcount != 1:
                    raise ValueError(
                        "Prescription status could not be updated."
                    )

                # Save all changes together.
                connection.commit()

            except Exception:
                # Undo every change if any operation fails.
                connection.rollback()
                raise

        return True

    def get_low_stock_items(self):

        with self.__database.managed_connection() as connection:

            results = connection.execute("""
                SELECT
                    b.branch_id,
                    b.branch_name,
                    m.medicine_code,
                    m.name AS medicine_name,
                    COALESCE(s.quantity, 0) AS quantity,
                    m.reorder_level
                FROM branches AS b
                CROSS JOIN medicines AS m
                LEFT JOIN stock AS s
                    ON s.branch_id = b.branch_id
                    AND s.medicine_code = m.medicine_code
                WHERE COALESCE(s.quantity, 0) <= m.reorder_level
                ORDER BY b.branch_name, m.name
            """).fetchall()

        return [dict(row) for row in results]

    def cancel_prescription(self, prescription_id):

        if (
            isinstance(prescription_id, bool)
            or not isinstance(prescription_id, int)
            or prescription_id <= 0
        ):
            raise ValueError("Prescription ID must be a positive integer.")

        with self.__database.managed_connection() as connection:

            try:
                connection.execute("BEGIN")

                prescription = connection.execute("""
                    SELECT status
                    FROM prescriptions
                    WHERE prescription_id = ?
                """, (prescription_id,)).fetchone()

                if prescription is None:
                    raise ValueError("Prescription does not exist.")

                if prescription["status"] != "pending":
                    raise ValueError(
                        "Only pending prescriptions can be cancelled."
                    )

                cursor = connection.execute("""
                    UPDATE prescriptions
                    SET status = 'cancelled'
                    WHERE prescription_id = ?
                    AND status = 'pending'
                """, (prescription_id,))

                if cursor.rowcount != 1:
                    raise ValueError("Prescription could not be cancelled.")

                connection.commit()

            except Exception:
                connection.rollback()
                raise

        return True

    def get_branches(self):
        """Return all registered pharmacy branches."""

        with self.__database.managed_connection() as connection:

            results = connection.execute("""
                SELECT branch_id, branch_name, location
                FROM branches
                ORDER BY branch_name
            """).fetchall()

        return [dict(row) for row in results]

    def get_medicines(self):
        """Return all registered medicines."""

        with self.__database.managed_connection() as connection:

            results = connection.execute("""
                SELECT
                    medicine_code,
                    name,
                    unit_price,
                    reorder_level,
                    medicine_type
                FROM medicines
                ORDER BY name
            """).fetchall()

        return [dict(row) for row in results]

    def get_stock_for_branch(self, branch_id):
        """Return medicine stock levels for a specific branch."""

        if (
            isinstance(branch_id, bool)
            or not isinstance(branch_id, int)
            or branch_id <= 0
        ):
            raise ValueError("A valid branch ID is required.")

        with self.__database.managed_connection() as connection:

            branch = connection.execute("""
                SELECT branch_id
                FROM branches
                WHERE branch_id = ?
            """, (branch_id,)).fetchone()

            if branch is None:
                raise ValueError("The specified branch does not exist.")

            results = connection.execute("""
                SELECT
                    m.medicine_code,
                    m.name AS medicine_name,
                    m.unit_price,
                    m.reorder_level,
                    COALESCE(s.quantity, 0) AS quantity,
                    m.medicine_type
                FROM medicines AS m
                LEFT JOIN stock AS s
                    ON s.medicine_code = m.medicine_code
                    AND s.branch_id = ?
                ORDER BY m.name
            """, (branch_id,)).fetchall()

        return [dict(row) for row in results]

    def get_prescription(self, prescription_id):
        """Return one prescription and its lines as a dictionary."""

        if (
            isinstance(prescription_id, bool)
            or not isinstance(prescription_id, int)
            or prescription_id <= 0
        ):
            raise ValueError("A valid prescription ID is required.")

        with self.__database.managed_connection() as connection:

            prescription = connection.execute("""
                SELECT
                    p.prescription_id,
                    p.patient_identifier,
                    p.branch_id,
                    b.branch_name,
                    p.prescriber_code,
                    p.status
                FROM prescriptions AS p
                JOIN branches AS b
                    ON p.branch_id = b.branch_id
                WHERE p.prescription_id = ?
            """, (prescription_id,)).fetchone()

            if prescription is None:
                raise ValueError("Prescription was not found.")

            lines = connection.execute("""
                SELECT
                    pl.medicine_code,
                    m.name AS medicine_name,
                    m.medicine_type,
                    m.unit_price,
                    pl.quantity
                FROM prescription_lines AS pl
                JOIN medicines AS m
                    ON pl.medicine_code = m.medicine_code
                WHERE pl.prescription_id = ?
                ORDER BY pl.line_id
            """, (prescription_id,)).fetchall()

        result = dict(prescription)
        result["lines"] = [dict(line) for line in lines]

        return result