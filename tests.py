import operations as cal

def run_tests():
    assert cal.addition(5, 3) == (True, 8), "Addition test 1 failed."
    assert cal.addition(-5, 3) == (True, -2), "Addition test 2 failed."
    assert cal.subtraction(10, 4) == (True, 6), "Subtraction test 1 failed."
    assert cal.subtraction(3, 10) == (True, -7), "Subtraction test 2 failed."
    assert cal.multiplication(6, 7) == (True, 42), "Multiplication test 1 failed."
    assert cal.multiplication(100, 0) == (True, 0), "Multiplication test 2 failed."
    assert cal.division(10, 2) == (True, 5.0), "Division test 1 failed."
    assert cal.division(7, 2) == (True, 3.5), "Division test 2 failed."
    assert cal.division(0, 5) == (True, 0), "Division test 3 failed."
    assert cal.division(10, 0) == (False, "Division by zero is not allowed."), "Division test 4 failed."
    print("All tests passed successfully!")