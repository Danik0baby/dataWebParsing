from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
import os

url = "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html"
headers = {
    "Accept": "*/*",
    "User-Agent": os.getenv("user_agent")

}

src = requests.get(url, headers=headers).text

with open("index.html", "w") as file:
    file.write(src)
