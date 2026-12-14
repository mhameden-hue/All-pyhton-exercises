# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
# 1. LIST OF PRODUCTS (Copy-paste from Moodle)
products = [
    "K1565_2017_ST7745", "T2432_2019_FE84",
    "T8551_2018_XA413", "T3345_2019_JK142",
    "Y51372_2019_HJ2", "Y76715_2017_AB3",
    "E98144_2018_21T", "T7733_2020_CE55",
    "E7614_2021_XZA784", "E9722_2017_MHE67",
    "Y82018_2020_FI95", "T61287_2021_IA293",
    "E9152_2019_TY5", "T774_2021_OB672"
]

# 2. ASK USER FOR THE YEAR
year = int(input("Search code for which year?:\n"))

# 3. CHECK EACH PRODUCT IN THE LIST
for product in products:
    parts = product.split("_")

    # parts[0] is the order code, parts[1] is the year
    if int(parts[1]) == year:
        print(parts[0])
