# Sherri Hill Prom Dresses Scraper

A Python script to scrape **in-stock product information** from the [Sherri Hill](https://www.sherrihill.com/) prom dresses collection and export it to an Excel file.


## Features

- Scrapes **in-stock variants** only.
- Extracts the following details for each product:
  - **Title** – Product name
  - **Description** – Product description (cleaned from HTML)
  - **Color** – Available color of the variant
  - **Size** – Available size of the variant
  - **Price** – Price of the variant
- Exports the data to an Excel file (`sherrihill_products.xlsx`) for easy analysis.


## Requirements

- Python 3.8+
- Python Libraries:
  - `requests`
  - `pandas`

Install dependencies using:

pip install requests pandas