# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
from functions import *

# Ask all participants separated by a comma and convert to a clean list
people_string = input("Write all participants, separated by a comma:\n")
people = people_string.split(",")
people = [p.strip() for p in people]

print()

# 1. Print the list in original order
show_numbered_list("Original order:", people)

# 2. Sort alphabetically by first name and print
people = sorted(people)
show_numbered_list("Alphabetic order by first name:", people)

# 3. Swap first and last names, sort alphabetically by last name, and print
people = [" ".join(reversed(p.split(" "))) for p in people]
people = sorted(people)
show_numbered_list("Alphabetic order by last name:", people)
