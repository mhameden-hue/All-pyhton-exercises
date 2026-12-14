# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
# Create at least 6 different movie dictionaries
movie1 = {
    "name": "Casablanca",
    "year": 1942
}

movie2 = {
    "name": "Forrest Gump",
    "year": 1994
}

movie3 = {
    "name": "Avatar",
    "year": 2009
}

movie4 = {
    "name": "Inception",
    "year": 2010
}

movie5 = {
    "name": "The Godfather",
    "year": 1972
}

movie6 = {
    "name": "Hero",
    "year": 2002
}

# Combine movies into one list
movies = [movie1, movie2, movie3, movie4, movie5, movie6]

# Create empty lists for old and new movies
old_movies = []
new_movies = []

# Process each movie in a loop and divide into lists based on release year
for movie in movies:
    if movie["year"] >= 2000:
        new_movies.append(movie["name"])
    else:
        old_movies.append(movie["name"])

# Print the new movies (released in 2000 or later)
print("These movies have been released in year 2000 or later:")
print(", ".join(new_movies))

print()

# Print the old movies (released before 2000)
print("These movies have been released before the year 2000:")
print(", ".join(old_movies))
