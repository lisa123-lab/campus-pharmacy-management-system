
from models.branch import Branch
from models.medicine import Medicine


class Stock:

    def __init__(self, branch, medicine, quantity=0):

        if not isinstance(branch, Branch):
            raise TypeError("A valid Branch object is required.")

        if not isinstance(medicine, Medicine):
            raise TypeError("A valid Medicine object is required.")

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity < 0
        ):
            raise ValueError("Stock quantity must be a non-negative integer.")

        self.__branch = branch
        self.__medicine = medicine
        self.__quantity = quantity

    @property
    def branch(self):
        return self.__branch

    @property
    def medicine(self):
        return self.__medicine

    @property
    def quantity(self):
        return self.__quantity

    def receive_stock(self, quantity):

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity <= 0
        ):
            raise ValueError("Received quantity must be a positive integer.")

        self.__quantity += quantity

    def remove_stock(self, quantity):

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity <= 0
        ):
            raise ValueError("Removal quantity must be a positive integer.")

        if quantity > self.__quantity:
            raise ValueError("Insufficient stock available.")

        self.__quantity -= quantity

    def is_low_stock(self):
        return self.__quantity <= self.__medicine.reorder_level
