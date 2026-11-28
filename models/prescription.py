
from models.branch import Branch
from models.prescription_line import PrescriptionLine


class Prescription:

    VALID_STATUSES = ("pending", "dispensed", "cancelled")

    def __init__(
        self,
        prescription_id,
        patient_identifier,
        branch,
        prescriber_code=None
    ):

        if (
            isinstance(prescription_id, bool)
            or not isinstance(prescription_id, int)
            or prescription_id <= 0
        ):
            raise ValueError("Prescription ID must be a positive integer.")

        if not isinstance(patient_identifier, str) or not patient_identifier.strip():
            raise ValueError("Patient identifier cannot be empty.")

        if not isinstance(branch, Branch):
            raise TypeError("A valid Branch object is required.")

        if prescriber_code is not None:
            if not isinstance(prescriber_code, str) or not prescriber_code.strip():
                raise ValueError("Prescriber code must be valid text.")

        self.__prescription_id = prescription_id
        self.__patient_identifier = patient_identifier.strip()
        self.__branch = branch
        self.__prescriber_code = (
            prescriber_code.strip()
            if prescriber_code is not None
            else None
        )

        self.__lines = []
        self.__status = "pending"

    @property
    def prescription_id(self):
        return self.__prescription_id

    @property
    def patient_identifier(self):
        return self.__patient_identifier

    @property
    def branch(self):
        return self.__branch

    @property
    def prescriber_code(self):
        return self.__prescriber_code

    @property
    def lines(self):
        return tuple(self.__lines)

    @property
    def status(self):
        return self.__status

    @property
    def total_amount(self):
        return sum(line.line_total for line in self.__lines)

    def add_line(self, prescription_line):

        if not isinstance(prescription_line, PrescriptionLine):
            raise TypeError("A valid PrescriptionLine object is required.")

        if self.__status != "pending":
            raise ValueError("Lines can only be added to pending prescriptions.")

        for existing_line in self.__lines:

            if (
                existing_line.medicine.medicine_code
                == prescription_line.medicine.medicine_code
            ):
                raise ValueError(
                    "This medicine already exists on the prescription."
                )

        self.__lines.append(prescription_line)

    def change_status(self, new_status):

        if not isinstance(new_status, str) or new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid prescription status.")

        if self.__status != "pending":
            raise ValueError("Only pending prescriptions can change status.")

        if new_status == "dispensed" and not self.__lines:
            raise ValueError("An empty prescription cannot be dispensed.")

        self.__status = new_status
