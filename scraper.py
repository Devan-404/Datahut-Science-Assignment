import csv
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
import time
import re

url = "https://www.nike.com/in/w/womens-shoes-5e1x6zy7ok"

products = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(url)

    for _ in range(10):
        page.mouse.wheel(0, 3000)
        time.sleep(2)

    html = page.content()
    soup = BeautifulSoup(html, "lxml")

    cards = soup.find_all("div", {"data-testid": "product-card"})

    for card in cards:
        try:
            name = card.find("div", {"class": "product-card__title"}).text.strip()
            price = card.find("div", {"class": "product-price"}).text.strip()
            price = re.sub(r"[^\d₹.,]", "", price)

            link = card.find("a")["href"]
            if not link.startswith("http"):
                link = "https://www.nike.com" + link

            products.append({
                "Product Name": name,
                "Brand": "Nike",
                "Sale Price": price,
                "MRP": price,
                "URL": link
            })

        except:
            continue

    browser.close()

df = pd.DataFrame(products)

df.to_csv(
    "dataset.csv",
    index=False,
    encoding="utf-8-sig",
    quoting=csv.QUOTE_NONE,
    escapechar="\\"
)

print("Scraping completed successfully!")
