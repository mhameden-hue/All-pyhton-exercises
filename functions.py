# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.

import random
import json
# Function to read lines from a text file and return them as a clean list
def read_lines_from_file(filename):
    file = open(filename, "r", encoding="utf-8")
    lines = file.readlines()
    file.close()

    clean_lines = []
    for line in lines:
        clean_lines.append(line.strip())

    return clean_lines
# Function to read all messages from the guestbook file
def read_guestbook(filename):
    file = open(filename, "r", encoding="utf-8")
    lines = file.readlines()
    file.close()

    clean_lines = []
    for line in lines:
        clean_lines.append(line.strip())

    return clean_lines


# Function to append a new message to the guestbook file
def write_guestbook(filename, message):
    file = open(filename, "a", encoding="utf-8")
    file.write(message + "\n")
    file.close()
# Function to pick a random proverb from a list
def get_random_proverb(proverbs_list):
    max_index = len(proverbs_list) - 1
    random_index = random.randint(0, max_index)
    return proverbs_list[random_index]
# Function to read a JSON file and return its contents as Python data
def read_json_file(filename):
    file = open(filename, "r", encoding="utf-8")
    content = file.read()
    file.close()

    data = json.loads(content)
    return data
