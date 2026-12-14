# I used Gemini AI to understand how to pass the list of proverbs into get_random_proverb().

from functions import *

# Read proverbs from the file into a list
proverbs = read_lines_from_file("wisewords.txt")

# Get a random proverb using the function
chosen_proverb = get_random_proverb(proverbs)

# Print the result
print("Today's proverb:")
print(chosen_proverb)
