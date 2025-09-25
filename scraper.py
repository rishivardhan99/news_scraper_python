import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"

#Fetch the page
response = requests.get(url)

#  Parse the HTML
soup = BeautifulSoup(response.text, "html.parser")

#  Extract headlines (BBC uses <h2>)
headlines = soup.find_all("h2")

# Save to text file
with open("headlines.txt", "w", encoding="utf-8") as f:
    for i, h in enumerate(headlines, start=1):
        text = h.get_text(strip=True)
        if text:  # ignore empty
            print(f"{i}. {text}")
            f.write(f"{i}. {text}\n")
