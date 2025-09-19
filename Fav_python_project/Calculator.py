# Simple Calculator Program
import math
# Function to add two numbers
def add(a, b):
    return a + b

# Function to subtract second number from first
def subtract(a, b):
    return a - b

# Function to multiply two numbers
def multiply(a, b):
    return a * b

# Function to divide first number by second
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"
    
# Function to find the sqaure root of a number
def square_root(a, b):
    return math.sqrt(a, b) 

# Exponentiation function (x^y)
def exponential_fuction(a, b):
    return a ^ b
    
# 

# Display operation options to the user

while True:       # Allow user to perform multiple calculations without restarting the program
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. square root")
    print("6. exponential function")
    print("7. Exit")

    # Take input from the user for operation choice
    choice = input("Enter choice (1/2/3/4): ")

    # Perform calculation based on user's choice
    if choice == '1':
        # Get two numbers as input from the user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print("Result:", add(num1, num2))

    elif choice == '2':
        # Get two numbers as input from the user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print("Result:", subtract(num1, num2))

    elif choice == '3':
        # Get two numbers as input from the user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print("Result:", multiply(num1, num2))

    elif choice == '4':
          # Get two numbers as input from the user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print("Result:", divide(num1, num2))

    elif choice == '5':
        # Get two numbers as input from the user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print("Result:", square_root(num1, num2))

    elif choice == '6':
        print("Result:", exponential_fuction(num1, num2))
        # Get two numbers as input from the user
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
    elif choice == '7':
        print("You have come to the end of this basic calculator")    
        break    
    else:
        print("Invalid choice")