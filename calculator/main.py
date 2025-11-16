def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def power(a, b):
    return a ** b  

def modulus(a, b):
    return a % b

def test_answer():
    assert addition(2, 3) == 5
    assert subtraction(5, 2) == 3
    assert multiplication(3, 4) == 12
    assert division(10, 2) == 5
    assert power(2, 3) == 8
    assert modulus(10, 3) == 1