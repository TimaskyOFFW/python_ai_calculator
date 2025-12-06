#!/usr/bin/env python3
"""
Simple Console Calculator
Takes 3 inputs: first number, operation, second number
"""

def calculator():
    """Main calculator function"""
    try:
        # Get first number
        first = float(input("Enter first number: "))
        
        # Get operation
        operation = input("Enter operation (+, -, *, /): ")
        
        # Get second number
        second = float(input("Enter second number: "))
        
        # Perform calculation
        if operation == '+':
            result = first + second
        elif operation == '-':
            result = first - second
        elif operation == '*':
            result = first * second
        elif operation == '/':
            if second == 0:
                print("Error: Division by zero is not allowed!")
                return
            result = first / second
        else:
            print(f"Error: Invalid operation '{operation}'. Please use +, -, *, or /")
            return
        
        # Display result
        print(f"Result: {first} {operation} {second} = {result}")
        
    except ValueError:
        print("Error: Please enter valid numbers!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    calculator()

