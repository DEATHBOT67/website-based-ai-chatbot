import requests
from bs4 import BeautifulSoup
from chunker import clean_text, create_chunks


def fetch_html(url):
    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
        return response.text
    except Exception:
        return None


def parse_html(html):
    return BeautifulSoup(html, "html.parser")


def clean_html(soup):
    for tag in soup(["header", "footer", "nav", "script", "style", "aside"]):
        tag.decompose()
    return soup


def get_title(soup):
    if soup.title:
        return soup.title.get_text(strip=True)
    return "No Title"


def extract_text(soup):
    text = soup.get_text(separator=" ")
    text = " ".join(text.split())
    return text


def crawl_website(url):
    html = fetch_html(url)
    if not html:
        return None

    soup = parse_html(html)
    soup = clean_html(soup)

    title = get_title(soup)
    raw_text = extract_text(soup)

    if len(raw_text) < 100:
        return None

    cleaned_text = clean_text(raw_text)

    chunks = create_chunks(
        text=cleaned_text, url=url, title=title, chunk_size=500, chunk_overlap=100
    )

    return chunks


if __name__ == "__main__":
    url = input("Enter website url: ").strip()
    data = crawl_website(url)

    if data:
        print("Title:", data[0]["metadata"]["title"])
        print("\nFirst chunk:\n")
        print(data[0]["text"][:500])
    else:
        print("No data extracted")
