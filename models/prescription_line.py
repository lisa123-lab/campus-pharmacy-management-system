
from models.medicine import Medicine


class PrescriptionLine:

    def __init__(self, medicine, quantity):

        if not isinstance(medicine, Medicine):
            raise TypeError("A valid Medicine object is required.")

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity <= 0
        ):
            raise ValueError(
                "Prescription quantity must be a positive integer."
            )

        self.__medicine = medicine
        self.__quantity = quantity

    @property
    def medicine(self):
        return self.__medicine

    @property
    def quantity(self):
        return self.__quantity

    @property
    def line_total(self):
        return self.__medicine.unit_price * self.__quantity
