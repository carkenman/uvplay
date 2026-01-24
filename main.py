import requests
from bs4 import BeautifulSoup

url = "https://example.com"
html = requests.get(url, timeout=10).text
title = BeautifulSoup(html, "html.parser").title.string.strip()

print(f"Fetched: {url}")
print(f"Title:   {title}")
