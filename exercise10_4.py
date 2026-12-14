# I used Gemini AI to understand how to access dictionary keys inside the JSON list.
# I also got help with using .upper() and .startswith() to filter countries by the starting letter.

from functions import *

# Read countries and capitals from the JSON file
countries_data = read_json_file("countries.json")

# Print all countries and capitals
print("All countries and capitals:")
for item in countries_data:
    print(f"{item['country']}: {item['capital']}")

# Extra task: Filter by starting letter
letter = input("\nFilter a country/capital with a starting letter:\n").strip().upper()

print("")
for item in countries_data:
    if item["country"].upper().startswith(letter):
        print(f"{item['country']}: {item['capital']}")
