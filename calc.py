while True:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    operation = input("Enter operation (+, -, *, /, quit): ").lower().strip()

    if operation == "quit":
        print("Calculator closed. Thank you!")
        break

    elif operation == "+" or operation == "add":
        result = num1 + num2
        print("Result:", result)

    elif operation == "-" or operation == "subtract":
        result = num1 - num2
        print("Result:", result)

    elif operation == "*" or operation == "multiply":
        result = num1 * num2
        print("Result:", result)

    elif operation == "/" or operation == "divide":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print("Result:", result)

    else:
        print("Error: Unknown operation.")