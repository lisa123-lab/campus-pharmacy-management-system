
from models.medicine import OrdinaryMedicine
from models.branch import Branch
from models.prescription_line import PrescriptionLine
from models.prescription import Prescription


def test_prescription():

    # Create a branch
    branch = Branch(1, "Main Campus", "Mukono")

    # Create medicines
    paracetamol = OrdinaryMedicine(
        "MED001", "Paracetamol", 500, 10
    )

    amoxicillin = OrdinaryMedicine(
        "MED002", "Amoxicillin", 1000, 5
    )

    # Create a prescription
    prescription = Prescription(
        1, "PAT-001", branch, "PRES-001"
    )

    # Add prescription lines
    line1 = PrescriptionLine(paracetamol, 10)
    line2 = PrescriptionLine(amoxicillin, 5)

    prescription.add_line(line1)
    prescription.add_line(line2)

    # Test prescription details
    assert prescription.prescription_id == 1
    assert prescription.patient_identifier == "PAT-001"
    assert prescription.branch == branch
    assert prescription.prescriber_code == "PRES-001"

    # Test prescription lines
    assert len(prescription.lines) == 2

    # Test total amount
    assert prescription.total_amount == 10000

    # Test initial status
    assert prescription.status == "pending"

    # Test duplicate medicine rejection
    try:
        prescription.add_line(
            PrescriptionLine(paracetamol, 3)
        )
        assert False, "Duplicate medicine was accepted."
    except ValueError:
        pass

    # Test dispensing status
    prescription.change_status("dispensed")
    assert prescription.status == "dispensed"

    # Test adding lines after dispensing
    try:
        prescription.add_line(line1)
        assert False, "Line was added to a dispensed prescription."
    except ValueError:
        pass

    # Test invalid status
    another = Prescription(2, "PAT-002", branch)

    try:
        another.change_status("processing")
        assert False, "Invalid status was accepted."
    except ValueError:
        pass

    # Test empty prescription cannot be dispensed
    try:
        another.change_status("dispensed")
        assert False, "Empty prescription was dispensed."
    except ValueError:
        pass

    print("Prescription class tests passed.")


if __name__ == "__main__":
    test_prescription()
