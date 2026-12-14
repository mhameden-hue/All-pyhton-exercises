# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
from functions import *

# Ask the user for hours, minutes, and seconds
h = int(input("Give hours:\n"))
min_val = int(input("Give minutes:\n"))
sec = int(input("Give seconds:\n"))

# Call the function and store the returned integer
result = count_seconds(h, min_val, sec)

# Print the final result
print(f"{result} seconds in total.")
