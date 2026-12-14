# I used Google Gemini AI in this exercise to understand the logic, check syntax, and debug errors.
# The final code structure was reviewed and tested by me.
from PIL import Image, ImageDraw

# Create a 500 x 300 image with a purple background (RGB)
img = Image.new("RGB", (500, 300), (102, 51, 153))
draw = ImageDraw.Draw(img)

# Ask the user for text and draw it in the lower left corner in orange
user_text = input("Give some text to draw:\n")
draw.text((40, 220), user_text, fill=(255, 165, 0))

# Draw a white upside-down triangle in the center
triangle_points = [(150, 70), (350, 70), (250, 230)]
draw.polygon(triangle_points, fill=(255, 255, 255))

# Draw a blue circle inside the triangle (bounding box: top-left to bottom-right)
circle_box = [195, 75, 305, 185]
draw.ellipse(circle_box, fill=(0, 80, 255))

# Save and show the image
img.save("output.png")
img.show()
