# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
# Create separate lists for each category
fruits = ["apple", "pear", "banana"]
berries = ["strawberry", "blueberry", "blackberry"]
vegetables = ["carrot", "kale", "cucumber"]

# Create the main inventory list containing the other lists
inventory = [fruits, berries, vegetables]

# Outer loop: process each list within the inventory list
for category in inventory:
    # Inner loop: process each food item within the current list
    for food in category:
        print(food)
