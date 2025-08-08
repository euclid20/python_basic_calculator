#Basic Calculator Program
#I will use a while loop to repeatedly ask for the 1st number until a valid number is provided
while True:
    try:
        num1 = float(input("Enter the first number:"))
        break
    except ValueError:# returns error because float is used to convert numeric values and not strings or any other type
        print("Invalid input. Please enter a valid number.")
#Same to the second number
while True:
    try:
        num2 = float(input("Enter the second number:"))
        break
    except ValueError:
        print("Invalid input. Please enter a valid number.")
#Asks for a valid operation
while True:
    operation = input("Enter a mathematical operation(+, -, *, /):")
    if operation in ['+', '-', '*', '/']:
        break
    else:
        print("Invalid operation. Please enter +, -, *, or /")        
#Code implemented by calculator
if operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

elif operation == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

elif operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")

elif operation == '/':
    if num2 == 0:
        print("Error! Cannot divide by zero")
    else:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")

else:
    print("Invalid operation. Please enter +, -, *, or /")