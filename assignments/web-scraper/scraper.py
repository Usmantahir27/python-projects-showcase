import requests
from bs4 import BeautifulSoup

URL = 'https://example.com'
OUTPUT_FILE = 'titles.txt'


def fetch_html(url: str) -> str:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def parse_titles(html: str) -> list[str]:
    soup = BeautifulSoup(html, 'html.parser')
    return [tag.get_text(strip=True) for tag in soup.find_all(['h1', 'h2', 'h3'])]


def save_titles(titles: list[str], path: str) -> None:
    with open(path, 'w', encoding='utf-8') as file:
        for title in titles:
            file.write(title + '\n')


def main() -> None:
    html = fetch_html(URL)
    titles = parse_titles(html)

    if not titles:
        print('No titles found. Update the parser or the target URL.')
        return

    save_titles(titles, OUTPUT_FILE)
    print(f'Saved {len(titles)} titles to {OUTPUT_FILE}')


if __name__ == '__main__':
    main()
