def addition(num1, num2):
    return True, num1 + num2
def subtraction(num1, num2):
    return True, num1 - num2
def multiplication(num1, num2):
    return   True, num1 * num2
def division(num1, num2):
    if num2 == 0:
        return False, "Division by zero is not allowed."
    else:
        return True, num1 / num2