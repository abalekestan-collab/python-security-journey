print("--- Division Calculator ---")
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# We TRY to do the risky code
try:
    result = num1 / num2
except ZeroDivisionError:
    print("Security Alert: You cannot divide by zero!")

    print("The program continues safely.")