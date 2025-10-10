from qatest.unittest.calculator.add import add
from qatest.unittest.calculator.divide import divide
from qatest.unittest.calculator.multiply import multiply
from qatest.unittest.calculator.subtract import subtract

def my_calculator(operation, x, y):
    if operation == "+":
        return add(x, y)
    elif operation == "-":
        return subtract(x, y)
    elif operation == "*":
        return multiply(x, y)
    elif operation == "/":
        return divide(x, y)
    else:
        return "error: Invalid operation"
