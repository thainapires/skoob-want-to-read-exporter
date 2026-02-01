from playwright.sync_api import sync_playwright
from dotenv import load_dotenv
import os

STATE_FILE = os.getenv("SKOOB_STATE_FILE", "skoob_state.json")
BASE_URL = os.getenv("BASE_URL", "https://www.skoob.com.br")
HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=HEADLESS)
    context = browser.new_context()
    page = context.new_page()

    page.goto(BASE_URL)

    print("➡️ Faça login manualmente no navegador aberto.")
    print("➡️ Depois de logar, vá até a aba 'Quero ler'.")
    input("Pressione ENTER quando terminar...")

    context.storage_state(path=STATE_FILE)
    browser.close()