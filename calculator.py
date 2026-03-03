# #calculator
# Task 4 – Object-Oriented Programming
# Author: Somaia Mahmoud Shapaan

class calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Error! Division by zero."
        return a / b


calc = calculator()
print(calc.add(10, 5))       # 15
print(calc.subtract(10, 5))  # 5
print(calc.multiply(10, 5))  # 50
print(calc.divide(10, 5))    # 2.0
print(calc.divide(10, 0))    # Error! Division by zero.
