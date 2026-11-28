
import tempfile
from pathlib import Path

from database.db import PharmacyDatabase
from models.medicine import OrdinaryMedicine, ControlledMedicine
from models.branch import Branch
from models.prescription_line import PrescriptionLine
from services.pharmacy_service import PharmacyService


def get_stock(database, branch_id, medicine_code):

    with database.managed_connection() as connection:

        result = connection.execute("""
            SELECT quantity
            FROM stock
            WHERE branch_id = ?
            AND medicine_code = ?
        """, (branch_id, medicine_code)).fetchone()

        return result["quantity"] if result else None


def get_status(database, prescription_id):

    with database.managed_connection() as connection:

        result = connection.execute("""
            SELECT status
            FROM prescriptions
            WHERE prescription_id = ?
        """, (prescription_id,)).fetchone()

        return result["status"] if result else None


def test_atomic_dispensing():

    with tempfile.TemporaryDirectory() as temporary_folder:

        database_path = Path(temporary_folder) / "test_pharmacy.db"

        database = PharmacyDatabase(database_path)
        database.create_tables()

        service = PharmacyService(database)

        # ------------------------------------------------
        # 1. Prepare branches, medicines and prescribers
        # ------------------------------------------------

        branch = Branch(1, "Main Campus Pharmacy", "Mukono")
        service.register_branch(branch)

        paracetamol = OrdinaryMedicine(
            "MED001", "Paracetamol", 500, 10
        )

        ibuprofen = OrdinaryMedicine(
            "MED002", "Ibuprofen", 1000, 5
        )

        morphine = ControlledMedicine(
            "MED003", "Morphine", 1500, 2
        )

        service.register_medicine(paracetamol)
        service.register_medicine(ibuprofen)
        service.register_medicine(morphine)

        service.register_prescriber(
            "PRES001", "Prescriber A"
        )

        service.register_prescriber(
            "PRES002", "Prescriber B"
        )

        # Deactivate Prescriber B.
        service.set_prescriber_status("PRES002", False)

        # Receive initial stock.
        service.receive_stock(branch, paracetamol, 10)
        service.receive_stock(branch, ibuprofen, 5)
        service.receive_stock(branch, morphine, 10)

        # ------------------------------------------------
        # 2. Successful multi-line dispensing
        # ------------------------------------------------

        successful_prescription = service.create_prescription(
            "PAT001",
            branch,
            [
                PrescriptionLine(paracetamol, 2),
                PrescriptionLine(ibuprofen, 1)
            ]
        )

        assert service.dispense_prescription(
            successful_prescription
        ) is True

        assert get_stock(database, 1, "MED001") == 8
        assert get_stock(database, 1, "MED002") == 4

        assert get_status(
            database, successful_prescription
        ) == "dispensed"

        # ------------------------------------------------
        # 3. Insufficient stock and transaction rollback
        # ------------------------------------------------

        insufficient_prescription = service.create_prescription(
            "PAT002",
            branch,
            [
                PrescriptionLine(paracetamol, 3),
                PrescriptionLine(ibuprofen, 6)
            ]
        )

        try:
            service.dispense_prescription(
                insufficient_prescription
            )

            assert False, "Insufficient stock was accepted."

        except ValueError:
            pass

        # Neither medicine should have been deducted.
        assert get_stock(database, 1, "MED001") == 8
        assert get_stock(database, 1, "MED002") == 4

        # The prescription must remain pending.
        assert get_status(
            database, insufficient_prescription
        ) == "pending"

        # ------------------------------------------------
        # 4. Controlled medicine without authorisation
        # ------------------------------------------------

        missing_prescriber_prescription = service.create_prescription(
            "PAT003",
            branch,
            [PrescriptionLine(morphine, 1)]
        )

        try:
            service.dispense_prescription(
                missing_prescriber_prescription
            )

            assert False, "Controlled medicine without a prescriber was accepted."

        except ValueError:
            pass

        assert get_stock(database, 1, "MED003") == 10

        assert get_status(
            database, missing_prescriber_prescription
        ) == "pending"

        # ------------------------------------------------
        # 5. Controlled medicine with an inactive prescriber
        # ------------------------------------------------

        inactive_prescriber_prescription = service.create_prescription(
            "PAT004",
            branch,
            [PrescriptionLine(morphine, 1)],
            "PRES002"
        )

        try:
            service.dispense_prescription(
                inactive_prescriber_prescription
            )

            assert False, "An inactive prescriber was accepted."

        except ValueError:
            pass

        assert get_stock(database, 1, "MED003") == 10

        # ------------------------------------------------
        # 6. Reject repeat dispensing
        # ------------------------------------------------

        try:
            service.dispense_prescription(
                successful_prescription
            )

            assert False, "A dispensed prescription was dispensed again."

        except ValueError:
            pass

        assert get_stock(database, 1, "MED001") == 8
        assert get_stock(database, 1, "MED002") == 4

        # ------------------------------------------------
        # 7. Reject cancelled prescriptions
        # ------------------------------------------------

        cancelled_prescription = service.create_prescription(
            "PAT005",
            branch,
            [PrescriptionLine(paracetamol, 1)]
        )

        # Set cancellation directly for this test.
        with database.managed_connection() as connection:

            connection.execute("""
                UPDATE prescriptions
                SET status = 'cancelled'
                WHERE prescription_id = ?
            """, (cancelled_prescription,))

            connection.commit()

        try:
            service.dispense_prescription(
                cancelled_prescription
            )

            assert False, "A cancelled prescription was dispensed."

        except ValueError:
            pass

        assert get_stock(database, 1, "MED001") == 8

        assert get_status(
            database, cancelled_prescription
        ) == "cancelled"

    print("Atomic dispensing tests passed.")
    print("Successful multi-line dispensing verified.")
    print("Insufficient stock correctly triggers rollback.")
    print("Unauthorised controlled medicines rejected.")
    print("Repeat dispensing rejected.")
    print("Cancelled prescriptions rejected.")
    print("No unintended stock deductions occurred.")


if __name__ == "__main__":
    test_atomic_dispensing()
