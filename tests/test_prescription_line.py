
from models.medicine import OrdinaryMedicine
from models.prescription_line import PrescriptionLine


def test_prescription_line():

    medicine = OrdinaryMedicine(
        "MED001", "Paracetamol", 500, 10
    )

    line = PrescriptionLine(medicine, 10)

    # Test medicine association
    assert line.medicine == medicine

    # Test quantity
    assert line.quantity == 10

    # Test line total
    assert line.line_total == 5000

    # Test invalid zero quantity
    try:
        PrescriptionLine(medicine, 0)
        assert False, "Zero quantity was accepted."
    except ValueError:
        pass

    # Test invalid negative quantity
    try:
        PrescriptionLine(medicine, -5)
        assert False, "Negative quantity was accepted."
    except ValueError:
        pass

    # Test invalid decimal quantity
    try:
        PrescriptionLine(medicine, 2.5)
        assert False, "Decimal quantity was accepted."
    except ValueError:
        pass

    print("PrescriptionLine class tests passed.")


if __name__ == "__main__":
    test_prescription_line()
