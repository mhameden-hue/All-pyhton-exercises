# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
# creat alist of cities
cities = ['Rome','Athens','Stockholm','London','Dublin','Paris']

# sort the list by alphabet order
cities.sort()

# for loop to print the cities with their index

for x in range(len(cities)):
    print(str(x + 1) + ": " + cities[x])

