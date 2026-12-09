print("Welcome to the club!")

print("How old are you?")
age = int(input())

if age >= 21:
    print("You get a VIP wristband!")
elif age >= 18:
    print("You can come in, but no VIP.")
else:
    print("Sorry, you are too young")

print("Have a nice day.")