import requests
from bs4 import BeautifulSoup

# Student Details
print("Name: Anchal Yadav")
print("Roll No: S121")
print()

# Step 1: Get Wikipedia Homepage
url = "https://www.wikipedia.org/"

# User-Agent to get the webpage properly
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print()

# Step 2: Parse HTML
soup = BeautifulSoup(response.text, "html.parser")


# ------------------------------------------------
# 1. FIRST 3 PARAGRAPHS
# ------------------------------------------------
print("===== FIRST 3 PARAGRAPHS =====")

paragraphs = soup.find_all("p")

if len(paragraphs) > 0:
    for i, paragraph in enumerate(paragraphs[:3], 1):
        print("Paragraph", i, ":")
        print(paragraph.get_text(" ", strip=True))
        print()
else:
    print("No <p> tags found on Wikipedia homepage.")
    print()


# ------------------------------------------------
# 2. ALL IMAGE SRC URLs
# ------------------------------------------------
print("===== IMAGE SRC URLS =====")

images = soup.find_all("img")

if len(images) > 0:
    for i, image in enumerate(images, 1):
        src = image.get("src")

        if src:
            if src.startswith("//"):
                src = "https:" + src

            print("Image", i, ":", src)
else:
    print("No images found.")

print()


# ------------------------------------------------
# 3. TOTAL NUMBER OF LINKS
# ------------------------------------------------
print("===== TOTAL NUMBER OF LINKS =====")

links = soup.find_all("a")

print("Total Links:", len(links))

print()

# Also print link names and URLs
print("===== FIRST 10 LINKS =====")

for i, link in enumerate(links[:10], 1):
    link_text = link.get_text(" ", strip=True)
    link_url = link.get("href")

    print("Link", i)
    print("Text:", link_text)
    print("URL:", link_url)
    print()


# ------------------------------------------------
# 4. ALL HEADINGS
# ------------------------------------------------
print("===== ALL HEADINGS =====")

headings = soup.find_all(["h1", "h2", "h3"])

if len(headings) > 0:
    for heading in headings:
        print(
            heading.name.upper(),
            ":",
            heading.get_text(" ", strip=True)
        )
else:
    print("No headings found.")

print()


# ------------------------------------------------
# 5. ALL LANGUAGE NAMES
# ------------------------------------------------
print("===== LANGUAGE NAMES =====")

languages = soup.select(".central-featured-lang strong")

if len(languages) > 0:
    for language in languages:
        print(language.get_text(" ", strip=True))
else:
    print("No languages found.")
