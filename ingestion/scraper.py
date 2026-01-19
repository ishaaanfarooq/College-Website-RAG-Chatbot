import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque

from config import START_URLS

MAX_PAGES = 60   # you can increase later


SKIP_EXTENSIONS = (
    ".pdf", ".jpg", ".jpeg", ".png", ".gif",
    ".zip", ".rar", ".doc", ".docx", ".xls", ".xlsx"
)


def is_valid(url, base_netloc):
    parsed = urlparse(url)
    return (
        parsed.scheme in ("http", "https")
        and parsed.netloc == base_netloc
    )


def clean_url(url):
    url = url.split("#")[0]
    if url.endswith("/"):
        url = url[:-1]
    return url


def extract_text(html):
    soup = BeautifulSoup(html, "lxml")

    # remove scripts and styles
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)
    text = " ".join(text.split())

    return text


def crawl_site():
    visited = set()
    pages = []

    for start_url in START_URLS:
        base_netloc = urlparse(start_url).netloc
        queue = deque([clean_url(start_url)])

        while queue and len(pages) < MAX_PAGES:
            url = queue.popleft()

            if url in visited:
                continue

            print("Crawling:", url)
            visited.add(url)

            try:
                r = requests.get(url, timeout=15)
            except Exception:
                continue

            text = extract_text(r.text)
            pages.append({"url": url, "text": text})

            soup = BeautifulSoup(r.text, "lxml")

            for tag in soup.find_all("a", href=True):
                link = urljoin(url, tag["href"])
                link = clean_url(link)

                if link.lower().endswith(SKIP_EXTENSIONS):
                    continue

                if is_valid(link, base_netloc) and link not in visited:
                    queue.append(link)

    print(f"Total pages crawled: {len(pages)}")
    return pages


# compatibility with ingestion pipeline
def scrape_pages():
    return crawl_site()
