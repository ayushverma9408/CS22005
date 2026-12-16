from pathlib import Path
import csv

import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
csv_file = Path(__file__).with_name("products.csv")

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    products = soup.find_all("article", class_="product_pod")

    saved_count = 0
    with csv_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Product Name", "Price"])

        for product in products:
            title_tag = product.select_one("h3 a")
            price_tag = product.select_one(".price_color")

            # Ignore a card if the expected fields are missing.
            if title_tag is None or price_tag is None:
                continue

            name = title_tag.get("title", title_tag.get_text(strip=True))
            price = price_tag.get_text(strip=True)

            writer.writerow([name, price])
            saved_count += 1
            print(name, price)

    print(f"\n{saved_count} books saved.")
    print("Data saved to:", csv_file)

except requests.exceptions.RequestException as error:
    print("Could not retrieve the catalogue:", error)
