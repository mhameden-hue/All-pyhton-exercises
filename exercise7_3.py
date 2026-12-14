# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
# Create the shopcart list containing dictionaries
shopcart = [
    {"name": "Beehive - lamp", "price": 999.9},
    {"name": "Malm - bed", "price": 169.9},
    {"name": "Moomin - mug set", "price": 59.9},
    {"name": "Nemo - divan", "price": 699.9},
    {"name": "Ritz - armchair", "price": 369.9}
]

# Create total variable with start value 0
total = 0

print("Receipt:")

# Process each product dictionary in the list using a single loop
for product in shopcart:
    print(f"  - {product['name']}")
    total = total + product["price"]

# Round the final sum to two decimals
total = round(total, 2)

print()
print(f"Total sum: {total} €.")
print("Please come again!")
