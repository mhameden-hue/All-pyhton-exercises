# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
from colorama import Back, init

# Initialize colorama with automatic color reset
init(autoreset=True)

# Search for prime numbers between 2 and 100
for number in range(2, 101):
    is_prime = True

    # Check if number is divisible by any integer from 2 up to number - 1
    for divisor in range(2, number):
        if number % divisor == 0:
            is_prime = False
            break

    # Print prime numbers with green background and others with red background
    if is_prime:
        print(Back.GREEN + str(number))
    else:
        print(Back.RED + str(number))
