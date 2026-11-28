
import math
from abc import ABC, abstractmethod


class Medicine(ABC):

    def __init__(self, medicine_code, name, unit_price, reorder_level):

        if not isinstance(medicine_code, str) or not medicine_code.strip():
            raise ValueError("Medicine code must be non-empty text.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Medicine name must be non-empty text.")

        if (
            isinstance(unit_price, bool)
            or not isinstance(unit_price, (int, float))
            or unit_price <= 0
            or (isinstance(unit_price, float) and not math.isfinite(unit_price))
        ):
            raise ValueError("Unit price must be a positive, finite number.")

        if (
            isinstance(reorder_level, bool)
            or not isinstance(reorder_level, int)
            or reorder_level < 0
        ):
            raise ValueError("Reorder level must be a non-negative integer.")

        self.__medicine_code = medicine_code.strip()
        self.__name = name.strip()
        self.__unit_price = unit_price
        self.__reorder_level = reorder_level

    @property
    def medicine_code(self):
        return self.__medicine_code

    @property
    def name(self):
        return self.__name

    @property
    def unit_price(self):
        return self.__unit_price

    @property
    def reorder_level(self):
        return self.__reorder_level

    @abstractmethod
    def requires_authorisation(self):
        pass


class OrdinaryMedicine(Medicine):

    def requires_authorisation(self):
        return False


class ControlledMedicine(Medicine):

    def requires_authorisation(self):
        return True
