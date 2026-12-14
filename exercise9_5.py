# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
from functions import *

running = True

while running:
    operation = int(input("Select the operation (1-3), 0 stops the application:\n"))

    if operation == 1:
        w = float(input("Give box width:\n"))
        h = float(input("Give box height:\n"))
        d = float(input("Give box depth:\n"))
        result = box_volume(w, h, d)
        print(f"Box volume: {result} m3\n")

    elif operation == 2:
        r = float(input("Give ball radius:\n"))
        result = ball_volume(r)
        print(f"Ball volume: {result} m3\n")

    elif operation == 3:
        r = float(input("Give pipe radius:\n"))
        length = float(input("Give pipe length:\n"))
        result = pipe_volume(r, length)
        print(f"Pipe volume: {result} m3\n")

    elif operation == 0:
        print("Thank you for using our application!")
        running = False
