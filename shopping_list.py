def show_menu():
    print("\n--- Shopping List Menu ---")
    print("1. Add an item")
    print("2. View the list")
    print("3. Quit")

def add_item(my_list):
    new_item = input("What do you want to add? ")
    my_list.append(new_item)
    print(new_item + " has been added!")

def view_list(my_list):
    print("Here is your list:")
    if len(my_list) == 0:
        print("The list is empty.")
    else:
        print(my_list)

# This is the main engine of the app
def main():
    shopping_list = []  # Start with an empty list
    
    # while True means "loop forever until we hit a 'break'"
    while True:
        show_menu()
        choice = input("Enter a number (1-3): ")
        
        if choice == "1":
            add_item(shopping_list)
        elif choice == "2":
            view_list(shopping_list)
        elif choice == "3":
            print("Goodbye!")
            break  # This stops the infinite loop
        else:
            print("Invalid choice.")

# Start the app
main()