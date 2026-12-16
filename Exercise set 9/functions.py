import math
import random


# Function to calculate the volume of a box
def box_volume(width, height, depth):
    volume = width * height * depth
    return round(volume, 2)


# Function to calculate the volume of a ball
def ball_volume(radius):
    volume = (4 * math.pi * (radius ** 3)) / 3
    return round(volume, 2)


# Function to calculate the volume of a pipe
def pipe_volume(radius, length):
    volume = math.pi * (radius ** 2) * length
    return round(volume, 2)
# Function to print personal information without parameters
def show_personal_info():
    print("John Williams")
    print("Rovaniemi")
    print("Software engineer")
# Function to calculate total seconds from hours, minutes, and seconds
def count_seconds(hours, minutes, seconds):
    total = (hours * 3600) + (minutes * 60) + seconds
    return total
# Function to validate an ISSN serial number and return a Boolean
def magazine_serial_check(serial):
    is_valid = True

    # Check if length is 9 and the middle character (index 4) is a dash
    if len(serial) != 9 or serial[4] != "-":
        is_valid = False
    else:
        # Remove the dash from the serial
        numbers_only = serial.replace("-", "")

        # Check if the remaining string has 8 characters and all are digits
        if len(numbers_only) != 8 or not numbers_only.isdigit():
            is_valid = False

    return is_valid

# Function to print a title and a numbered list without any if-statements
def show_numbered_list(title, data):
    print(title)
    counter = 1
    for item in data:
        print(f"{counter}. {item}")
        counter = counter + 1
    print()

# Function to generate 7 unique random lottery numbers between 1 and 40
def generate_lotto():
    lotto_numbers = []

    while len(lotto_numbers) < 7:
        number = random.randint(1, 40)
        if number not in lotto_numbers:
            lotto_numbers.append(number)

    lotto_numbers.sort()
    return lotto_numbers






