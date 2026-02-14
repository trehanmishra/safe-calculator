print("Safe Calculator")
while True:
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Enter the operator {+,-,*,/}: ")
        num2 = float(input("Enter the second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2
        else:
            print("Invalid operation")
            continue

        print("Result =", result)

    except ValueError:
        print("Please enter numbers only!")

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed")

    choice = input("Do you want to continue? {Y/N}: ")
    if choice.upper() != "Y":
        print("Thank you for your time, goodbye!")
        break
        
