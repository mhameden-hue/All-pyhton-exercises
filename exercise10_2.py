from functions import *

# Ask the user whether they want to read or write
choice = input("Would you like to read or write into the guestbook? (r/w)\n").strip().lower()

if choice == "r":
    messages = read_guestbook("guestbook.txt")
    for msg in messages:
        print(msg)
elif choice == "w":
    new_message = input("Write a new message:\n")
    write_guestbook("guestbook.txt", new_message)