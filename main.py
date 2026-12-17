import csv
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = soup.select("article.product_pod")

books = []

for product in products:

    title = product.h3.a["title"]

    price = product.select_one(".price_color").text
    price = float(price.replace("Â£", "").replace("£", ""))

    availability = product.select_one(
        ".availability"
    ).text.strip()

    book = {
        "title": title,
        "price": price,
        "availability": availability
    }

    books.append(book)


with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:

    fieldnames = ["title", "price", "availability"]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()

    writer.writerows(books)

print("Arquivo CSV criado com sucesso!")


print(books)
print(f"\nTotal de livros coletados: {len(books)}")
