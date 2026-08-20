import requests
from bs4 import BeautifulSoup

# Student Details
print("Name: Anchal Yadav")
print("Roll No: S121")
print()

# Step 1: Get the webpage
url = "https://www.facebook.com/"
response = requests.get(url)

# Step 2: Parse the HTML
soup = BeautifulSoup(response.text, "html.parser")

# Step 3: Extract information

# Title of the page
print("Page Title:", soup.title.string)

# All headings (h1)
for heading in soup.find_all("h1"):
    print("Heading:", heading.get_text())

# First 5 links
for link in soup.find_all("a", href=True)[:5]:
    print("Link Text:", link.get_text(), "| URL:", link["href"])
