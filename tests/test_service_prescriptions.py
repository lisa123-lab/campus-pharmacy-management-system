
import tempfile
from pathlib import Path

from database.db import PharmacyDatabase
from models.medicine import OrdinaryMedicine
from models.branch import Branch
from models.prescription_line import PrescriptionLine
from services.pharmacy_service import PharmacyService


def test_prescription_creation():

    with tempfile.TemporaryDirectory() as temporary_folder:

        database_path = Path(temporary_folder) / "test_pharmacy.db"

        database = PharmacyDatabase(database_path)
        database.create_tables()

        service = PharmacyService(database)

        # Register a branch.
        branch = Branch(1, "Main Campus Pharmacy", "Mukono")
        service.register_branch(branch)

        # Register medicines.
        paracetamol = OrdinaryMedicine(
            "MED001", "Paracetamol", 500, 10
        )

        ibuprofen = OrdinaryMedicine(
            "MED002", "Ibuprofen", 1000, 5
        )

        service.register_medicine(paracetamol)
        service.register_medicine(ibuprofen)

        # Register a fictional prescriber.
        service.register_prescriber(
            "PRES001", "Prescriber A"
        )

        # Test a single-line prescription.
        single_line = [
            PrescriptionLine(paracetamol, 2)
        ]

        prescription_id_1 = service.create_prescription(
            "PAT001",
            branch,
            single_line
        )

        # Test a multi-line prescription.
        multiple_lines = [
            PrescriptionLine(paracetamol, 2),
            PrescriptionLine(ibuprofen, 1)
        ]

        prescription_id_2 = service.create_prescription(
            "PAT002",
            branch,
            multiple_lines,
            "PRES001"
        )

        with database.managed_connection() as connection:

            # Verify prescription records.
            prescriptions = connection.execute("""
                SELECT *
                FROM prescriptions
                ORDER BY prescription_id
            """).fetchall()

            assert len(prescriptions) == 2

            assert prescriptions[0]["patient_identifier"] == "PAT001"
            assert prescriptions[0]["status"] == "pending"

            assert prescriptions[1]["patient_identifier"] == "PAT002"
            assert prescriptions[1]["prescriber_code"] == "PRES001"
            assert prescriptions[1]["status"] == "pending"

            # Verify prescription lines.
            lines = connection.execute("""
                SELECT prescription_id, medicine_code, quantity
                FROM prescription_lines
                WHERE prescription_id = ?
                ORDER BY medicine_code
            """, (prescription_id_2,)).fetchall()

            assert len(lines) == 2
            assert lines[0]["medicine_code"] == "MED001"
            assert lines[1]["medicine_code"] == "MED002"

            # Remember the number of prescriptions.
            original_count = len(prescriptions)

        # Test empty prescription rejection.
        try:
            service.create_prescription(
                "PAT003", branch, []
            )

            assert False, "An empty prescription was accepted."

        except ValueError:
            pass

        # Test duplicate medicine line rejection.
        duplicate_lines = [
            PrescriptionLine(paracetamol, 2),
            PrescriptionLine(paracetamol, 3)
        ]

        try:
            service.create_prescription(
                "PAT004", branch, duplicate_lines
            )

            assert False, "Duplicate medicine lines were accepted."

        except ValueError:
            pass

        # Test unregistered medicine rejection.
        unregistered_medicine = OrdinaryMedicine(
            "MED999", "Unregistered Medicine", 700, 5
        )

        invalid_lines = [
            PrescriptionLine(unregistered_medicine, 1)
        ]

        try:
            service.create_prescription(
                "PAT005", branch, invalid_lines
            )

            assert False, "An unregistered medicine was accepted."

        except ValueError:
            pass

        # Confirm failed attempts did not create extra prescriptions.
        with database.managed_connection() as connection:

            final_count = connection.execute("""
                SELECT COUNT(*) AS total
                FROM prescriptions
            """).fetchone()["total"]

            assert final_count == original_count

    print("Prescription creation tests passed.")
    print("Single-line prescription verified.")
    print("Multi-line prescription verified.")
    print("Pending status and prescription details verified.")
    print("Empty and duplicate prescriptions rejected.")
    print("Unregistered medicines rejected.")
    print("Failed attempts leave no incomplete records.")


if __name__ == "__main__":
    test_prescription_creation()
