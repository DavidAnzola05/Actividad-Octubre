import pytest

def divide_DAAC(a_DAAC: float, b_DAAC: float) -> float:
    if b_DAAC == 0:
        raise ValueError("Cannot divide by zero")
    return a_DAAC / b_DAAC

def multiply_DAAC(a_DAAC: float, b_DAAC: float) -> float:
    return a_DAAC * b_DAAC

def test_divide_success_DAAC():
    assert divide_DAAC(10, 2) == 5.0
    assert divide_DAAC(-10, 5) == -2.0
    print("test_divide_success_DAAC passed")

def test_divide_by_zero_DAAC():
    try:
        divide_DAAC(10, 0)
    except ValueError as e:
        assert str(e) == "Cannot divide by zero"
        print("test_divide_by_zero_DAAC passed")

def test_multiply_success_DAAC():
    assert multiply_DAAC(5, 2) == 10.0
    assert multiply_DAAC(-3, 4) == -12.0
    print("test_multiply_success_DAAC passed")

if __name__ == "__main__":
    test_divide_success_DAAC()
    test_divide_by_zero_DAAC()
    test_multiply_success_DAAC()
    