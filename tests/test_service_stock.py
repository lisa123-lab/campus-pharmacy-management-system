
import tempfile
from pathlib import Path

from database.db import PharmacyDatabase
from models.medicine import OrdinaryMedicine
from models.branch import Branch
from services.pharmacy_service import PharmacyService


def test_receive_stock():

    with tempfile.TemporaryDirectory() as temporary_folder:

        database_path = Path(temporary_folder) / "test_pharmacy.db"

        database = PharmacyDatabase(database_path)
        database.create_tables()

        service = PharmacyService(database)

        # Register two branches.
        branch1 = Branch(1, "Main Campus Pharmacy", "Mukono")
        branch2 = Branch(2, "Satellite Pharmacy", "Mukono")

        service.register_branch(branch1)
        service.register_branch(branch2)

        # Register a medicine.
        medicine = OrdinaryMedicine(
            "MED001", "Paracetamol", 500, 10
        )

        service.register_medicine(medicine)

        # Test initial stock registration.
        assert service.receive_stock(branch1, medicine, 100) is True

        # Test additional stock received.
        service.receive_stock(branch1, medicine, 50)

        # Test that the second branch has independent stock.
        service.receive_stock(branch2, medicine, 30)

        with database.managed_connection() as connection:

            records = connection.execute("""
                SELECT branch_id, medicine_code, quantity
                FROM stock
                ORDER BY branch_id
            """).fetchall()

            assert len(records) == 2

            assert records[0]["quantity"] == 150
            assert records[1]["quantity"] == 30

        # Test invalid quantities.
        invalid_quantities = [0, -5, 2.5]

        for quantity in invalid_quantities:

            try:
                service.receive_stock(
                    branch1, medicine, quantity
                )

                assert False, (
                    f"Invalid quantity {quantity} was accepted."
                )

            except ValueError:
                pass

        print("Stock management tests passed.")
        print("New stock records are created correctly.")
        print("Additional deliveries update existing stock.")
        print("Branch inventories remain independent.")
        print("Invalid quantities are rejected.")


if __name__ == "__main__":
    test_receive_stock()
