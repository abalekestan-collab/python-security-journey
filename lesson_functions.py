# A function is a reusable recipe. We define it with "def".
def greet():
    print("Hello! Welcome to the system.")

# The function doesn't run until we "call" it.
print("--- Starting ---")
greet()
print("--- Ended ---")

# Functions can take inputs (parametrts)
def greet_by_name(name):
    print("Hello, " + name + "!")

greet_by_name("Stan")

# Functions can RETURN a value (send data back)
def add_numbers(num1, num2):
    total = num1 + num2
    return total

my_answer = add_numbers(10, 5)
print("The math result is: " + str(my_answer))