# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
import datetime
from colorama import Fore, init

# Initialize colorama so colors reset automatically after each print
init(autoreset=True)

# Save the current year (int) into a variable
year = datetime.date.today().year

# Create an empty list for birth years
ages = []

# First loop: ask the birth years of 5 people and add them to the list
for i in range(5):
    birth_year = int(input(f"Give the birth year of person {i + 1}:\n"))
    ages.append(birth_year)

# Second loop: process each birth year and check if age is between 0 and 125
for birth_year in ages:
    age = year - birth_year
    if 0 <= age <= 125:
        print(Fore.GREEN + f"{age} years old, age OK!")
    else:
        print(Fore.RED + f"{age} years old, incorrect age.")

# Print final message in normal text color
print("All done!")
