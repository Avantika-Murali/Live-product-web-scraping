import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL to scrape
url = "http://books.toscrape.com/catalogue/category/books/science_22/index.html"

# Send GET request
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Extract data
books = soup.find_all("article", class_="product_pod")
titles, prices, ratings = [], [], []

for book in books:
    titles.append(book.h3.a['title'])
    prices.append(book.find("p", class_="price_color").text)
    ratings.append(book.p['class'][1])

# Save to CSV
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Rating": ratings
})
df.to_csv("data/books.csv", index=False)
print("Scraping done! CSV saved.")
