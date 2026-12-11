# A list is a variable that holds multiple items in order.
# It uses square brackets [] and items are separated by commas.

fruits = ["Apple", "Banana", "Cherry"]

# 1. Print the whole list
print("My full list:")
print(fruits)

# 2. Access a specific item using an index number.
# COMPUTERS START COUNTING AT 0!
# So Apple is 0, Banana is 1, Cherry is 2.
print("The first fruit is: " + fruits[0])
print("The third fruit is: " + fruits[2])

# 3. Add an item to the end of the list using .append()
fruits.append("Orange")
print("After adding Orange:")
print(fruits)

# 4. Find out how many items are in the list using len()
print("The list has " +
      str(len(fruits)) + " items. ")

