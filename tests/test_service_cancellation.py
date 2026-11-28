
import tempfile
from pathlib import Path

from database.db import PharmacyDatabase
from models.branch import Branch
from models.medicine import OrdinaryMedicine
from models.prescription_line import PrescriptionLine
from services.pharmacy_service import PharmacyService


def test_prescription_cancellation():

    with tempfile.TemporaryDirectory() as temporary_folder:

        database_path = Path(temporary_folder) / "test_pharmacy.db"

        database = PharmacyDatabase(database_path)
        database.create_tables()

        service = PharmacyService(database)

        # Register a branch and medicine.
        branch = Branch(1, "Main Campus Pharmacy", "Mukono")
        medicine = OrdinaryMedicine("MED001", "Paracetamol", 500, 10)

        service.register_branch(branch)
        service.register_medicine(medicine)

        service.receive_stock(branch, medicine, 50)

        # Create a prescription that can be cancelled.
        prescription_id = service.create_prescription(
            "PATIENT001",
            branch,
            [PrescriptionLine(medicine, 2)]
        )

        # Cancel the pending prescription.
        assert service.cancel_prescription(prescription_id) is True

        with database.managed_connection() as connection:

            result = connection.execute("""
                SELECT status
                FROM prescriptions
                WHERE prescription_id = ?
            """, (prescription_id,)).fetchone()

        assert result["status"] == "cancelled"

            # Cancelling must not reduce available stock.
        with database.managed_connection() as connection:

            stock = connection.execute("""
                SELECT quantity
                FROM stock
                WHERE branch_id = ?
                AND medicine_code = ?
            """, (branch.branch_id, medicine.medicine_code)).fetchone()

        assert stock["quantity"] == 50

        # A cancelled prescription cannot be cancelled again.
        try:
            service.cancel_prescription(prescription_id)
            raise AssertionError("Repeated cancellation was not rejected.")
        except ValueError:
            pass

        # Create and dispense another prescription.
        dispensed_id = service.create_prescription(
            "PATIENT002",
            branch,
            [PrescriptionLine(medicine, 3)]
        )

        service.dispense_prescription(dispensed_id)

        # A dispensed prescription cannot be cancelled.
        try:
            service.cancel_prescription(dispensed_id)
            raise AssertionError("Cancellation of dispensed prescription was not rejected.")
        except ValueError:
            pass

        # A nonexistent prescription must be rejected.
        try:
            service.cancel_prescription(9999)
            raise AssertionError("Nonexistent prescription was not rejected.")
        except ValueError:
            pass

    print("Prescription cancellation tests passed.")
    print("Pending prescriptions can be cancelled.")
    print("Cancelled prescriptions cannot be cancelled again.")
    print("Dispensed prescriptions cannot be cancelled.")
    print("Nonexistent prescriptions are rejected.")


if __name__ == "__main__":
    test_prescription_cancellation()
