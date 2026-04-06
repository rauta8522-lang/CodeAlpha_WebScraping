import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Target Website
url = "https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

# 2. Scraping Logic
books = soup.find_all('article', class_='product_pod')
data_list = []

for book in books:
    title = book.h3.a['title']
    price = book.find('p', class_='price_color').text
    stock = book.find('p', class_='instock availability').text.strip()
    
    data_list.append({
        'Book Title': title,
        'Price': price,
        'Availability': stock
    })

# 3. Data Processing (Pandas)
df = pd.DataFrame(data_list)

# 4. CSV Save (Standard Requirement)
df.to_csv('CodeAlpha_Task1_Data.csv', index=False)

# 5. HTML Design (Impressive Step)
# Isse ek sundar web page ban jayega jismein aapka data table format mein hoga
html_design = f"""
<html>
<head>
    <title>CodeAlpha Web Scraping Result</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f4f4f9; }}
        h2 {{ color: #333; text-align: center; }}
        table {{ width: 100%; border-collapse: collapse; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 0 20px rgba(0,0,0,0.1); }}
        th, td {{ padding: 12px 15px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background-color: #007bff; color: white; }}
        tr:hover {{ background-color: #f1f1f1; }}
    </style>
</head>
<body>
    <h2>Scraped Books Dataset - CodeAlpha Internship</h2>
    {df.to_html(index=False)}
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_design)

print("Process Complete! CSV and HTML Web Page are ready.")