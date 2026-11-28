
from models.medicine import OrdinaryMedicine
from models.branch import Branch
from models.stock import Stock


def test_stock():

    # Create test objects
    medicine = OrdinaryMedicine(
        "MED001", "Paracetamol", 500, 10
    )

    branch = Branch(
        1, "Main Campus", "Mukono"
    )

    stock = Stock(branch, medicine, 20)

    # Test initial stock
    assert stock.quantity == 20

    # Test receiving stock
    stock.receive_stock(30)
    assert stock.quantity == 50

    # Test removing stock
    stock.remove_stock(15)
    assert stock.quantity == 35

    # Test low-stock detection
    low_stock = Stock(branch, medicine, 8)
    assert low_stock.is_low_stock() is True

    # Test sufficient stock
    assert stock.is_low_stock() is False

    # Test insufficient stock
    try:
        stock.remove_stock(100)
        assert False, "Insufficient stock was accepted."
    except ValueError:
        pass

    # Test invalid received quantity
    try:
        stock.receive_stock(-5)
        assert False, "Negative stock reception was accepted."
    except ValueError:
        pass

    # Test invalid initial quantity
    try:
        Stock(branch, medicine, -10)
        assert False, "Negative initial stock was accepted."
    except ValueError:
        pass

    print("Stock class tests passed.")


if __name__ == "__main__":
    test_stock()
