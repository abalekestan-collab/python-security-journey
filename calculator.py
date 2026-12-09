print("--- Simple Calculator")

print("Enter the first number:")
num1 = int(input())

print("Enter the second number:")
num2 = int(input())

print("Choose an operation (+, -, *, /):")
operation = input()

if operation == "+":
    result = num1 + num2
    print("The answer is: " + str(result))
elif operation == "*":
    result = num1 * num2
    print("The answer is: " + str(result))
elif operation == "/":
    result = num1 / num2
    print("The answer is: " + str(result))
else:
    print("Error: You typed an invalid operation:")
