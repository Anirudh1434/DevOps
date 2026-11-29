from abc import ABC, abstractmethod
class RefactCalc(ABC):
    @abstractmethod
    def execute(self, a,b): pass
    
class Add(RefactCalc):
    def execute(self, a, b):
        return a + b
class Subtract(RefactCalc):
    def execute(self, a, b):
        return a - b
class Multiply(RefactCalc):
    def execute(self, a, b):
        return a * b
class Divide(RefactCalc):
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
class Calculator:
    def __init__(self):
        self.operations = {
            "add": Add(),
            "subtract": Subtract(),
            "multiply": Multiply(),
            "divide": Divide(),
        }

    def calculate(self, a, b, operation):
        if operation not in self.operations:
            raise ValueError("Invalid operation")
        return self.operations[operation].execute(a, b)
if __name__ == "__main__":
    calc = Calculator()
    print("10+5=", calc.calculate(10, 5, 'add'))        # Output: 15
    print("10-5=", calc.calculate(10, 5, 'subtract'))   # Output: 5
    print("10*5=", calc.calculate(10, 5, 'multiply'))   # Output: 50
    print("10/5=", calc.calculate(10, 5, 'divide'))     # Output: 2.0