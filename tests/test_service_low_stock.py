
import tempfile
from pathlib import Path

from database.db import PharmacyDatabase
from models.branch import Branch
from models.medicine import OrdinaryMedicine
from services.pharmacy_service import PharmacyService


def test_low_stock_reporting():

    with tempfile.TemporaryDirectory() as temporary_folder:

        database_path = Path(temporary_folder) / "test_pharmacy.db"

        database = PharmacyDatabase(database_path)
        database.create_tables()

        service = PharmacyService(database)

        # Create and register two branches.
        main_branch = Branch(1, "Main Campus Pharmacy", "Mukono")
        satellite_branch = Branch(2, "Satellite Pharmacy", "Mukono")

        service.register_branch(main_branch)
        service.register_branch(satellite_branch)

        # Create and register three medicines.
        paracetamol = OrdinaryMedicine("MED001", "Paracetamol", 500, 10)
        ibuprofen = OrdinaryMedicine("MED002", "Ibuprofen", 1000, 5)
        amoxicillin = OrdinaryMedicine("MED003", "Amoxicillin", 1500, 2)

        service.register_medicine(paracetamol)
        service.register_medicine(ibuprofen)
        service.register_medicine(amoxicillin)

        # Main branch stock:
        service.receive_stock(main_branch, paracetamol, 5)
        service.receive_stock(main_branch, ibuprofen, 5)
        service.receive_stock(main_branch, amoxicillin, 10)

        # Satellite branch stock:
        # Paracetamol has no stock record at this branch.
        service.receive_stock(satellite_branch, ibuprofen, 8)
        service.receive_stock(satellite_branch, amoxicillin, 2)

        # Retrieve low-stock items.
        low_stock_items = service.get_low_stock_items()

        # Make results easy to check by branch and medicine.
        results = {
            (item["branch_id"], item["medicine_code"]): item
            for item in low_stock_items
        }

        # Main branch: below and exactly at reorder level.
        assert (1, "MED001") in results
        assert (1, "MED002") in results
        assert (1, "MED003") not in results

        # Satellite branch: missing stock and exactly at reorder level.
        assert (2, "MED001") in results
        assert (2, "MED002") not in results
        assert (2, "MED003") in results

        # Confirm the total number of low-stock records.
        assert len(low_stock_items) == 4

        # Check the returned information.
        assert results[(1, "MED001")]["quantity"] == 5
        assert results[(1, "MED002")]["quantity"] == 5
        assert results[(2, "MED001")]["quantity"] == 0
        assert results[(2, "MED003")]["quantity"] == 2

        assert results[(1, "MED001")]["branch_name"] == "Main Campus Pharmacy"
        assert results[(2, "MED003")]["medicine_name"] == "Amoxicillin"

    print("Low-stock reporting tests passed.")
    print("Medicines below reorder level identified.")
    print("Medicines at reorder level identified.")
    print("Medicines above reorder level excluded.")
    print("Missing stock records treated as zero.")
    print("Low-stock results separated by branch.")


if __name__ == "__main__":
    test_low_stock_reporting()
