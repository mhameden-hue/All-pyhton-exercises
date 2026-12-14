# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
from functions import *

# Ask the user for an ISSN-serial
code = input("Give an ISSN-serial:\n")

# Call the validation function and print the result based on Boolean return
if magazine_serial_check(code):
    print("Valid ISSN.")
else:
    print("Incorrect ISSN.")
