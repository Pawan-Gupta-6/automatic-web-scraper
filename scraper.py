import requests
from bs4 import BeautifulSoup
import schedule
import time
import csv

print("Script started...")

def scrape_website():
    url = "https://quotes.toscrape.com"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")

    # Prepare data for CSV
    data = []
    for i, quote in enumerate(quotes, 1):
        print(f"{i}. {quote.text}")
        data.append([i, quote.text])

    # Write to CSV file
    with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["S.No", "Quote"])
        writer.writerows(data)

    print("Quotes saved to quotes.csv")

# Schedule the scraper to run every 10 seconds (testing)
schedule.every(10).seconds.do(scrape_website)

while True:
    schedule.run_pending()
    time.sleep(1)
