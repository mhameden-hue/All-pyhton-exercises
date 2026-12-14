# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
import random
from colorama import Back, init

# Initialize colorama so background colors reset automatically after each print
init(autoreset=True)

# Generate a random number between 1 and 20 once before the loop
secret_number = random.randint(1, 20)

# Create helper variable
win = False

# Loop as long as win-variable is not True
while not win:
    guess = int(input("Guess the number (1-20):\n"))

    if guess > secret_number:
        print(Back.RED + "Too high.")
        print()
    elif guess < secret_number:
        print(Back.BLUE + "Too low.")
        print()
    else:
        print(Back.GREEN + "CONGRATULATIONS!")
        win = True
