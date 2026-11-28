
from models.branch import Branch


def test_branch():

    branch = Branch(1, "Main Campus", "Mukono")

    # Test properties
    assert branch.branch_id == 1
    assert branch.branch_name == "Main Campus"
    assert branch.location == "Mukono"

    # Test invalid branch ID
    try:
        Branch(0, "Main Campus", "Mukono")
        assert False, "Invalid branch ID was accepted."
    except ValueError:
        pass

    # Test empty branch name
    try:
        Branch(2, "   ", "Mukono")
        assert False, "Empty branch name was accepted."
    except ValueError:
        pass

    # Test empty location
    try:
        Branch(3, "Satellite Clinic", "   ")
        assert False, "Empty location was accepted."
    except ValueError:
        pass

    print("Branch class tests passed.")


if __name__ == "__main__":
    test_branch()
