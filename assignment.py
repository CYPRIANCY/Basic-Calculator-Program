def get_number(prompt):
    """Get a valid number from user input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def get_operation():
    """Get a valid operation from user input."""
    valid_operations = ['+', '-', '*', '/']
    while True:
        operation = input("Enter operation (+, -, *, /): ").strip()
        if operation in valid_operations:
            return operation
        else:
            print("Please enter a valid operation: +, -, *, or /")

def calculate(num1, num2, operation):
    """Perform the calculation based on the operation."""
    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 == 0:
            raise ValueError("Cannot divide by zero!")
        return num1 / num2

def main():
    """Main calculator function."""
    print("=== Basic Calculator ===")
    print("This calculator performs basic arithmetic operations.")
    print()
    
    try:
        # Get user inputs
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        operation = get_operation()
        
        # Perform calculation
        result = calculate(num1, num2, operation)
        
        # Display result
        # Format numbers to remove unnecessary decimal places
        if num1.is_integer():
            num1 = int(num1)
        if num2.is_integer():
            num2 = int(num2)
        if isinstance(result, float) and result.is_integer():
            result = int(result)
            
        print(f"\nResult: {num1} {operation} {num2} = {result}")
        
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
