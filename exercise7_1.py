# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
# Create the required nested dictionary
cafe = {
    "name": "Imaginary Cafe Ltd.",
    "website": "https://edu.frostbit.fi/sites/cafe/en",
    "categories": [
        "cafe",
        "tea",
        "lunch",
        "breakfast"
    ],
    "location": {
        "city": "Rovaniemi",
        "address": "Test address 22",
        "zip_code": "FI-96100"
    }
}

# Print cafe name and nested location values directly using keys
print(cafe["name"])
print(cafe["location"]["address"])
print(cafe["location"]["zip_code"] + " " + cafe["location"]["city"])
print()

# Print cafe website
print(cafe["website"])

# Join the categories list into a single comma-separated string and print
services = ", ".join(cafe["categories"])
print("Services: " + services)
