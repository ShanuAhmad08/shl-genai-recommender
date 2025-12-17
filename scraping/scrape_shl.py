from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.shl.com/solutions/products/product-catalog/")

time.sleep(10)  # wait for JS to load

links = driver.find_elements(By.XPATH, "//a[@href]")

urls = []

for link in links:
    href = link.get_attribute("href")
    if href and "/solutions/products/" in href and "job-solutions" not in href:
        urls.append(href)

driver.quit()

df = pd.DataFrame({"url": list(set(urls))})

print("Found assessments:", len(df))
df.to_csv("data/raw_catalogue.csv", index=False)