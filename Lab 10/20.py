from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"

try:
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; StudentLearningProject/1.0)"},
        timeout=15
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    headings = soup.find_all(["h1", "h2", "h3"])

    seen = set()

    for heading in headings:
        title = heading.get_text(" ", strip=True)
        link = heading.find("a", href=True)

        # Skip empty or repeated headlines.
        if not title or title in seen:
            continue
        seen.add(title)

        if link:
            full_url = urljoin(url, link["href"])
        else:
            full_url = "Not available"

        print("Headline:", title)
        print("Link:", full_url)
        print()

except requests.exceptions.RequestException as error:
    print("Could not retrieve the news page:", error)
