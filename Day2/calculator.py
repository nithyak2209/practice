num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

if operation == "+":
    print("Output:", num1 + num2)
elif operation == "-":
    print("Output:", num1 - num2)
elif operation == "*":
    print("Output:", num1 * num2)
elif operation == "/":
    if num2 != 0:
        print("Output:", num1 / num2)
    else:
        print("Division by zero is not possible.")
else:
    print("Invalid operation")