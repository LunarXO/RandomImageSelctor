import requests
from datetime import datetime

# Image dimensions
width = 800
height = 600

# Picsum random image URL
url = f"https://picsum.photos/{width}/{height}"

# Fetch the image
response = requests.get(url)

# Generate unique filename
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"random_image_{timestamp}.jpg"

# Save image to file
with open(filename, "wb") as file:
    file.write(response.content)

print(f"Random image saved as {filename}")