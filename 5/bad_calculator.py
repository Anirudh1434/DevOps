class calculator:
    def calculate(self, a, b, operation):
        if operation == 'add':
            return a + b
        elif operation == 'subtract':
            return a - b
        elif operation == 'multiply':
            return a * b
        elif operation == 'divide':
            if b == 0:
                raise ValueError("Cannot divide by zero")
            return a / b
        else:
            raise ValueError("Invalid operation")
if __name__ == "__main__":
    calc = calculator()
    print("10+5=", calc.calculate(10, 5, 'add'))        # Output: 15
    print("10-5=", calc.calculate(10, 5, 'subtract'))   # Output: 5
    print("10*5=", calc.calculate(10, 5, 'multiply'))   # Output: 50
    print("10/5=", calc.calculate(10, 5, 'divide'))     # Output: 2.0
