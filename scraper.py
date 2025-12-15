import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from models import Article

HEADERS = {"User-Agent": "PythonScraper/1.0"}

def fetch_html(url: str) -> str:
    r = requests.get(url, headers=HEADERS, timeout=10)
    r.raise_for_status()
    return r.text

def scrape_wikipedia_headings(url: str, limit: int = 15):
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")

    results = []
    for h in soup.find_all("h2"):
        span = h.find("span", class_="mw-headline")
        if not span:
            continue

        title = span.get_text(strip=True)
        sid = span.get("id", "")
        if title and sid:
            results.append(
                Article(title, url + "#" + sid, "wikipedia")
            )

        if len(results) >= limit:
            break

    return results

def scrape_hackernews_titles(limit: int = 15):
    base = "https://news.ycombinator.com/"
    html = fetch_html(base)
    soup = BeautifulSoup(html, "html.parser")

    results = []
    links = soup.select("span.titleline a")

    for a in links[:limit]:
        title = a.get_text(strip=True)
        href = urljoin(base, a.get("href", ""))
        results.append(Article(title, href, "hackernews"))

    return results
