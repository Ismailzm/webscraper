This project is a simple web scraper that extracts the latest news headlines from a public news website using Python, requests, and BeautifulSoup.

 Objective

Scrape top headlines from a news website and store them in a .txt file.

 Tools & Technologies

Python

Requests

BeautifulSoup (bs4)

 Deliverables

Python Script: scraper.py

Output File: headlines.txt

 How It Works

Sends an HTTP GET request to the news website

Fetches the HTML page

Parses <h2> and <h3> tags (common headline tags)

Extracts the text content

Saves all collected headlines into headlines.txt

 Code Overview

The script uses:

requests.get() → to download the webpage

BeautifulSoup() → to parse the HTML

.find_all() → to locate headline tags

Standard file handling → to save output

 How to Run

Install dependencies:

pip install requests beautifulsoup4


Run the script:

python scraper.py


After running, check the file:

headlines.txt


It will contain the extracted headlines.

📝 Sample Output (headlines.txt)
1. India reports increase in tech hiring
2. New update released for Android devices
3. Government announces new digital policy
