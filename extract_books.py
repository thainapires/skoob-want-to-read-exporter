from playwright.sync_api import sync_playwright, TimeoutError
from dotenv import load_dotenv
import argparse
import os
import csv
import re

load_dotenv()

USER_ID = os.getenv("SKOOB_USER_ID")
STATE_FILE = os.getenv("SKOOB_STATE_FILE", "skoob_state.json")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
BASE_URL = os.getenv("BASE_URL", "https://www.skoob.com.br")

VALID_SHELVES = {
    "all": "Todos",
    "want_to_read": "Quero ler",
    "reading": "Lendo",
    "read": "Lidos",
    "abandoned": "Abandonados",
    "rereading": "Relendo",
    "favorited": "Favoritos",
    "desired": "Desejados",
    "rated": "Avaliados",
    "reviewed": "Resenhados",
    "owned": "Tenho",
    "lent": "Emprestei",
    "reading_goal": "Meta de leitura",
    "ebook": "Ebook/Digital",
    "audiobook": "Audiobook"
}

STATUS_MAP = {
    "Read": "Lido",
    "WantToRead": "Quero ler",
    "Reading": "Lendo",
    "Abandoned": "Abandonado",
    "Rereading": "Relendo",
}

def extract_books(filter_name: str):
    books = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS)
        context = browser.new_context(storage_state=STATE_FILE)
        page = context.new_page()
        page.set_default_timeout(60000)

        page_number = 1

        while True:
            base_url = f"{BASE_URL}/pt/user/{USER_ID}/bookshelf"

            params = [f"page={page_number}"]

            if filter_name != "all":
                params.insert(0, f"filter={filter_name}")

            url = f"{base_url}?{'&'.join(params)}"

            print("➡️ Extracting:", url)

            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_selector('div.relative.flex.flex-col', timeout=15000)
            except TimeoutError:
                print("⚠️ Timeout when loading the page, exiting.")
                break

            cards = page.query_selector_all('div.relative.flex.flex-col')
            print("📚 Books found:", len(cards))

            if not cards:
                print("⚠️ No book was found, exiting.")
                break

            for card in cards:
                title_el = card.query_selector("h2")
                author_el = card.query_selector("h3")
                img_el = card.query_selector('img[alt^="Capa do livro"]')
                status_el = card.query_selector("svg[class*='text-status']")

                title = title_el.inner_text().strip() if title_el else None
                author = author_el.inner_text().strip() if author_el else None
                cover_url = img_el.get_attribute("src") if img_el else None

                pages = None
                spans = card.query_selector_all("span.text-\\[10px\\]")
                for span in spans:
                    texto = span.inner_text().lower()
                    if "página" in texto:
                        match = re.search(r"\d+", texto)
                        if match:
                            pages = int(match.group())
                            break

                status = None

                if status_el:
                    class_attr = status_el.get_attribute("class")
                    if class_attr:
                        match = re.search(r"text-status([A-Za-z]+)", class_attr)
                        if match:
                            status = match.group(1)
                            status = STATUS_MAP.get(status, status)

                if title:
                    books.append({
                        "title": title,
                        "author": author,
                        "pages": pages,
                        "cover": cover_url,
                        "status": status,
                    })

            print(f"📄 Page {page_number} extracted\n")
            page_number += 1

        browser.close()

    return books


def save_csv(books, output_file):
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Título", "Autor", "Páginas", "Capa", "Status"])

        for livro in books:
            writer.writerow([
                livro["title"],
                livro["author"],
                livro["pages"],
                livro["cover"],
                livro["status"]
            ])

def main():
    parser = argparse.ArgumentParser(
        description="Extract books from Skoob shelves to CSV."
    )

    parser.add_argument(
        '--shelf',
        required=True,
        choices=VALID_SHELVES.keys(),
        help="The shelf to extract books from."
    )

    parser.add_argument(
        "--output",
        help="Output CSV file name.",
    )

    args = parser.parse_args()

    output_file = (
        args.output
        if args.output
        else f"skoob_{args.shelf}.csv"
    )

    print(f"📚 Bookshelf: {VALID_SHELVES[args.shelf]}")
    books = extract_books(args.shelf)
    save_csv(books, output_file)

    print(f"✅ {len(books)} books saved in {output_file}")


if __name__ == "__main__":
    main()