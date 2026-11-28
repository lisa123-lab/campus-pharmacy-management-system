
import tempfile
from pathlib import Path

from database.db import PharmacyDatabase
from models.medicine import OrdinaryMedicine, ControlledMedicine
from models.branch import Branch
from services.pharmacy_service import PharmacyService


def test_registration():

    # Create an isolated temporary database for this test
    with tempfile.TemporaryDirectory() as temporary_folder:

        database_path = Path(temporary_folder) / "test_pharmacy.db"

        database = PharmacyDatabase(database_path)
        database.create_tables()

        service = PharmacyService(database)

        # Create sample medicine objects
        ordinary = OrdinaryMedicine(
            "MED001", "Paracetamol", 500, 10
        )

        controlled = ControlledMedicine(
            "MED002", "Morphine", 1500, 5
        )

        # Register both medicines
        assert service.register_medicine(ordinary) is True
        assert service.register_medicine(controlled) is True

        # Create and register a branch
        branch = Branch(
            1, "Main Campus Pharmacy", "Mukono"
        )

        assert service.register_branch(branch) is True

        # Verify the saved database records
        with database.managed_connection() as connection:

            medicines = connection.execute("""
                SELECT medicine_code, medicine_type
                FROM medicines
                ORDER BY medicine_code
            """).fetchall()

            branches = connection.execute("""
                SELECT branch_id, branch_name, location
                FROM branches
            """).fetchall()

            assert len(medicines) == 2
            assert medicines[0]["medicine_type"] == "ordinary"
            assert medicines[1]["medicine_type"] == "controlled"

            assert len(branches) == 1
            assert branches[0]["branch_name"] == "Main Campus Pharmacy"
            assert branches[0]["location"] == "Mukono"

        # Test duplicate medicine rejection
        try:
            service.register_medicine(ordinary)
            assert False, "Duplicate medicine was accepted."
        except ValueError:
            pass

        # Test duplicate branch rejection
        try:
            service.register_branch(branch)
            assert False, "Duplicate branch was accepted."
        except ValueError:
            pass

    print("Service registration tests passed.")
    print("Ordinary and controlled medicines registered correctly.")
    print("Branch registration verified.")
    print("Duplicate registrations rejected.")


if __name__ == "__main__":
    test_registration()
