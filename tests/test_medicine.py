
from models.medicine import (
    Medicine,
    OrdinaryMedicine,
    ControlledMedicine
)


def test_medicine_classes():

    ordinary = OrdinaryMedicine(
        "MED001", "Paracetamol", 500, 10
    )

    controlled = ControlledMedicine(
        "MED002", "Morphine", 1500, 5
    )

    # Test inherited attributes
    assert ordinary.medicine_code == "MED001"
    assert ordinary.name == "Paracetamol"
    assert ordinary.unit_price == 500
    assert ordinary.reorder_level == 10

    # Test polymorphism
    assert ordinary.requires_authorisation() is False
    assert controlled.requires_authorisation() is True

    # Test validation
    try:
        OrdinaryMedicine("MED003", "Ibuprofen", 0, 5)
        assert False, "Invalid price was accepted."
    except ValueError:
        pass

    # Test abstraction
    try:
        Medicine("MED004", "Test", 100, 5)
        assert False, "Abstract class was instantiated."
    except TypeError:
        pass

    print("Medicine class tests passed.")


if __name__ == "__main__":
    test_medicine_classes()
