# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
import json
import urllib.request

# Download weather data from the internet
url = "https://edu.frostbit.fi/api/weather/"
req = urllib.request.Request(url)
raw_data = urllib.request.urlopen(req).read().decode("UTF-8")
weather = json.loads(raw_data)

# Create helper variables for strongest and weakest wind
smallest_wind = 0
biggest_wind = 0
smallest_city = ""
biggest_city = ""

# Create helper variables for regional averages (Extra task)
lapland_sum = 0
lapland_count = 0

middle_sum = 0
middle_count = 0

south_sum = 0
south_count = 0

# Process each city measurement in the weather list
for item in weather:
    wind = item["wind"]
    city = item["location"]
    area = item["area"]

    # Check if current wind speed is bigger than biggest_wind
    if wind > biggest_wind:
        biggest_wind = wind
        biggest_city = city

    # Check if current wind speed is smaller than smallest_wind (or first check)
    if wind < smallest_wind or smallest_wind == 0:
        smallest_wind = wind
        smallest_city = city

    # Sum wind speeds and count cities per area
    if area == "lapland":
        lapland_sum = lapland_sum + wind
        lapland_count = lapland_count + 1
    elif area == "middle":
        middle_sum = middle_sum + wind
        middle_count = middle_count + 1
    elif area == "south":
        south_sum = south_sum + wind
        south_count = south_count + 1

# Calculate regional averages and round to one decimal
lapland_avg = round(lapland_sum / lapland_count, 1)
middle_avg = round(middle_sum / middle_count, 1)
south_avg = round(south_sum / south_count, 1)

# Print the strongest and weakest wind results
print(f"Strongest wind today at location: {biggest_city}, {biggest_wind} m/s")
print(f"Weakest wind today at location: {smallest_city}, {smallest_wind} m/s")
print()

# Print the average wind speeds per area
print(f"Average wind, Lapland: {lapland_avg} m/s")
print(f"Average wind, Middle part of Finland: {middle_avg} m/s")
print(f"Average wind, Southern Finland: {south_avg} m/s")
