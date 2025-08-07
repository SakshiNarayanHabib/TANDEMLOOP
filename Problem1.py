class Calculator:
    def __init__(self, a, b, operation_type):
        self.a = a
        self.b = b
        self.operation_type = operation_type

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Error: Division by zero!"

    def perform_operation(self):
        if self.operation_type == 'addition':
            return self.add()
        elif self.operation_type == 'subtraction':
            return self.subtract()
        elif self.operation_type == 'multiplication':
            return self.multiply()
        elif self.operation_type == 'division':
            return self.divide()
        else:
            return "Invalid operation type!"


# Runtime input from the user
try:
    a = float(input("Enter the first number (a): "))
    b = float(input("Enter the second number (b): "))
    operation_type = input("Enter the operation type (addition, subtraction, multiplication, division): ").lower()

    # Create the calculator object
    calc = Calculator(a, b, operation_type)
    
    # Perform the operation and display the result
    result = calc.perform_operation()
    print(f"The result of {operation_type} is: {result}")
except ValueError:
    print("Invalid input! Please enter numeric values for 'a' and 'b'.")
