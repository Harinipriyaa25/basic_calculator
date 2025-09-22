#Calculator:
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

def modulus(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a % b

def power(a, b):
    return a ** b

def floor_divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a // b


while True:
    calculator_operation = input("Enter + or - or * or / or % or ** or //  :")
    value1 = int(input("Enter the first value:"))
    value2 = int(input("Enter the second value:"))

    if calculator_operation == "+":
        print(value1 + value2)
    elif calculator_operation == "-":
        print(value1 - value2)
    elif calculator_operation == "*":
        print(value1 * value2)
    elif calculator_operation == "/":
        if value2 == 0:
            print("Error: Divsion by zero")
        else:
            print(value1 / value2)
    elif calculator_operation == "%":
        if value2 == 0:
            print("Error: Divsion by zero")
        else:
            print(value1 % value2)
    elif calculator_operation == "**":
        print(value1 ** value2)
    elif calculator_operation == "//":
        if value2 == 0:
            print("Error: Divsion by zero")
        else:
            print(value1 // value2)
    else:
        print("Invalid Operation")
    
    