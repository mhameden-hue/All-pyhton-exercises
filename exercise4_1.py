# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
# Variable declarations with example values
date = "12.8.2020"
client_name = "John Doe"
year_of_birth = 1984
balance = 345

# Combine variables into a single new variable using f-string
summary = f"{client_name} ({year_of_birth}), balance: {balance} €, updated on {date}."

# Print the output
print(summary)
