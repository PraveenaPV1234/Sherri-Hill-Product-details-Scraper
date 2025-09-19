import requests
import pandas as pd
url = "https://sherrihill.com/collections/prom-dresses/products.json"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer": "https://www.sherrihill.com/collections/prom-dresses"
}

response = requests.get(url, headers=headers)
data = response.json()
products = data.get("products", [])
rows = []
for product in products: 
    # Title
    title = product.get("title")
    # Body/Description
    body = product.get("body_html","")
    body=body.replace("<p>", "").replace("</p>", "").strip()
    if product.get("variants"):
        color_size_map = {}
        for variant in product["variants"]:
            color = variant.get("option1") #color
            size = variant.get("option2")  #size
            available = variant.get("available", False) #Stock availability
            price = float(variant.get("price", "0")) #price
            if available:  
                if color not in color_size_map:
                    color_size_map[color] = []
                color_size_map[color].append({
                "size": size,
                "price": price
            })
        # Flatten for Excel
        for color, variants in color_size_map.items():
            for v in variants:
                rows.append({
                    "Title": title,
                    "Description": body,
                    "Color": color,
                    "Size": v["size"],
                    "Price":  f"{v['price']:.2f}"
                })
# Create DataFrame and export to Excel
df = pd.DataFrame(rows)
df.to_excel("sherrihill_products.xlsx", index=False)
print("Exported to sherrihill_products.xlsx successfully!")

  