import requests
from bs4 import BeautifulSoup
import json

base_url = "https://books.toscrape.com/catalogue/page-{}.html"
data = []

for page in range(1,51):
    url = base_url.format(page)
    print(f'Scraping page {page} ...')

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.find_all("article", class_="product_pod")

    # if page is empty STOP
    if not products:
        print("No more products found. Stopping.")
        break

    for product in products:
        title = product.h3.a["title"]

        img = product.find("img")
        image_url = img["src"].replace("../../", "https://books.toscrape.com/")
        alt_text = img.get("alt", "")

        data.append({
            "title": title,
            "image_url": image_url,
            "alt_text": alt_text
         })

with open("results.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print("Scraping completed. Results saved to results.json")
