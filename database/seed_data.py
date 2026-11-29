
from database.db import PharmacyDatabase
from services.pharmacy_service import PharmacyService
from models.branch import Branch
from models.medicine import OrdinaryMedicine, ControlledMedicine


def seed_database():
    database = PharmacyDatabase()
    database.create_tables()

    service = PharmacyService(database)

    # Sample branches
    branches = [
        Branch(1, "Main Campus Pharmacy", "Main Campus"),
        Branch(2, "Medical Campus Pharmacy", "Medical Campus"),
    ]

    # Sample medicines
    medicines = [
        OrdinaryMedicine("MED001", "Paracetamol", 500, 10),
        OrdinaryMedicine("MED003", "Ibuprofen", 800, 10),
        ControlledMedicine("MED002", "Codeine", 1500, 5),
    ]

    # Register branches if they do not already exist
    for branch in branches:
        try:
            service.register_branch(branch)
        except ValueError:
            pass

    # Register medicines if they do not already exist
    for medicine in medicines:
        try:
            service.register_medicine(medicine)
        except ValueError:
            pass

    # Register fictional authorised prescriber
    try:
        service.register_prescriber(
            "PRES001",
            "Sample Authorised Prescriber"
        )
    except ValueError:
        pass

    # Receive sample stock
    stock_records = [
        (branches[0], medicines[0], 50),
        (branches[0], medicines[1], 20),
        (branches[0], medicines[2], 15),
        (branches[1], medicines[0], 30),
        (branches[1], medicines[1], 5),
        (branches[1], medicines[2], 10),
    ]

    for branch, medicine, quantity in stock_records:
        with database.managed_connection() as connection:
            existing = connection.execute(
                """
                SELECT quantity
                FROM stock
                WHERE branch_id = ? AND medicine_code = ?
                """,
                (branch.branch_id, medicine.medicine_code)
            ).fetchone()

        if existing is None:
            service.receive_stock(branch, medicine, quantity)

    print("Sample database initialised successfully.")
    print("Branches: 2")
    print("Medicines: 3")
    print("Authorised prescribers: 1")
    print("Sample stock records: 6")


if __name__ == "__main__":
    seed_database()
