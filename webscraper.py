import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    url = "https://timesofindia.indiatimes.com/"   # news website

    # Send request with a User-Agent
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(url, headers=headers)

    # Check if request is successful
    if response.status_code != 200:
        print("Failed to fetch the website. Status Code:", response.status_code)
        return

    # Parse the HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find headlines (many websites use <h2> or <h3>)
    headlines = soup.find_all(["h2", "h3"])

    # Extract text only
    final_headlines = [h.get_text(strip=True) for h in headlines if h.get_text(strip=True)]

    # Save to txt file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, headline in enumerate(final_headlines, start=1):
            file.write(f"{i}. {headline}\n")

    print("Scraping complete! Headlines saved to headlines.txt")


# Run the function
scrape_headlines()
