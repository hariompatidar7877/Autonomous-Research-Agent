import requests
from bs4 import BeautifulSoup


class WebScraper:

    def scrape(self, url):

        try:
            response = requests.get(url, timeout=5)

            soup = BeautifulSoup(response.text, "html.parser")

            paragraphs = soup.find_all("p")

            text = " ".join(
                p.get_text() for p in paragraphs[:5]
            )

            return text

        except Exception as e:
            return f"Scraping failed: {str(e)}"