from functions import *

# Read the contents of artists.txt using the function
albums = read_lines_from_file("artists.txt")

# Print the title and each line with an arrow
print("Some of the best-selling music albums in history:\n")

for album in albums:
    print(f"-> {album}")