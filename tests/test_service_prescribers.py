
import tempfile
from pathlib import Path

from database.db import PharmacyDatabase
from services.pharmacy_service import PharmacyService


def test_prescriber_management():

    with tempfile.TemporaryDirectory() as temporary_folder:

        database_path = Path(temporary_folder) / "test_pharmacy.db"

        database = PharmacyDatabase(database_path)
        database.create_tables()

        service = PharmacyService(database)

        # Register a fictional prescriber.
        assert service.register_prescriber(
            "PRES001", "Prescriber A"
        ) is True

        # Confirm that the active prescriber is authorised.
        assert service.is_prescriber_authorised("PRES001") is True

        # Confirm that unknown prescribers are not authorised.
        assert service.is_prescriber_authorised("PRES999") is False

        # Confirm that an empty code is not authorised.
        assert service.is_prescriber_authorised("") is False

        # Test duplicate prescriber rejection.
        try:
            service.register_prescriber(
                "PRES001", "Prescriber A"
            )

            assert False, "Duplicate prescriber was accepted."

        except ValueError:
            pass

        # Deactivate the registered prescriber.
        assert service.set_prescriber_status(
            "PRES001", False
        ) is True

        assert service.is_prescriber_authorised("PRES001") is False

        # Reactivate the prescriber.
        assert service.set_prescriber_status(
            "PRES001", True
        ) is True

        assert service.is_prescriber_authorised("PRES001") is True

        # Test updating an unknown prescriber.
        try:
            service.set_prescriber_status("PRES999", False)

            assert False, "Unknown prescriber was updated."

        except ValueError:
            pass

    print("Prescriber management tests passed.")
    print("Prescriber registration verified.")
    print("Duplicate codes rejected.")
    print("Activation and deactivation verified.")
    print("Unauthorised prescribers correctly rejected.")


if __name__ == "__main__":
    test_prescriber_management()
