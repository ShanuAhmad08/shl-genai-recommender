import requests
from bs4 import BeautifulSoup
import pandas as pd
from tqdm import tqdm

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"

rows = []

session = requests.Session()
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = session.get(CATALOG_URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

cards = soup.select("a.product-card")

for card in tqdm(cards):
    name = card.get_text(strip=True)
    href = card.get("href")

    if not href:
        continue

    url = BASE_URL + href

    # Ignore pre-packaged job solutions
    if "job" in name.lower():
        continue

    rows.append({
        "assessment_name": name,
        "assessment_url": url
    })

df = pd.DataFrame(rows).drop_duplicates()

print("Total assessments scraped:", len(df))

df.to_csv("data/shl_catalog.csv", index=False)