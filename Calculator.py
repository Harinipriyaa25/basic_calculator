#Calculator:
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
    
    