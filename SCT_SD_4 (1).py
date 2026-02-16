"""
Simple E-Commerce Product Scraper
Extracts product names, prices, and ratings from websites and saves to CSV

Usage:
    python scraper.py

Requirements:
    pip install requests beautifulsoup4
"""

import requests
from bs4 import BeautifulSoup
import csv
import re


def scrape_products(url, num_pages=1):
    """Scrape products from website"""
    products = []
    
    for page in range(1, num_pages + 1):
        print(f"Scraping page {page}...")
        
        # Fetch webpage
        try:
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
            soup = BeautifulSoup(response.content, 'html.parser')
        except Exception as e:
            print(f"Error: {e}")
            continue
        
        # Find products (customize these selectors for your website)
        product_items = soup.find_all('article', class_='product_pod')
        
        for item in product_items:
            try:
                # Extract name
                name = item.find('h3').find('a')['title']
                
                # Extract price
                price_text = item.find('p', class_='price_color').text
                price = float(re.search(r'[\d.]+', price_text).group())
                
                # Extract rating
                rating_class = item.find('p', class_='star-rating')['class'][1]
                ratings = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
                rating = ratings.get(rating_class, 0)
                
                products.append({
                    'name': name,
                    'price': price,
                    'rating': rating
                })
            except:
                continue
        
        print(f"Found {len(product_items)} products")
    
    return products


def save_to_csv(products, filename='products.csv'):
    """Save products to CSV file"""
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['name', 'price', 'rating'])
        writer.writeheader()
        writer.writerows(products)
    print(f"\nSaved {len(products)} products to {filename}")


# Main program
if __name__ == "__main__":
    print("=== Product Scraper ===\n")
    
    # Example: scraping a demo website
    url = "https://books.toscrape.com"
    
    # Scrape products
    products = scrape_products(url, num_pages=2)
    
    # Show sample
    print(f"\nSample products:")
    for p in products[:3]:
        print(f"- {p['name']}: ${p['price']} ({p['rating']}/5)")
    
    # Save to CSV
    save_to_csv(products)
    
    print("\nDone!")