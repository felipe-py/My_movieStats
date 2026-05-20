# Arquivo: get_letterboxd_data.py
from datetime import date
from pathlib import Path
from playwright.sync_api import sync_playwright

download_directory = Path("Data/LetterboxdData")

def get_letterboxd_data():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(accept_downloads=True)

        print("Starting Letterboxd website")

        page.goto("https://letterboxd.com/settings/data")

        page.fill("input[name='username']", "FelipeSilva87")
        page.fill("input[name='password']", "123qwe")
        page.click("button[type='submit']")

        print("Aguardando login...")
        page.wait_for_url("**/settings/data")
        page.wait_for_load_state("networkidle")
        print("Searching data")

        page.click("text=EXPORT YOUR DATA")
        
        with page.expect_download() as download_info:
            page.click("text=EXPORT DATA")

        download = download_info.value

        download = page.wait_for_event("download")
        target_path = download_directory / f"letterboxd_data_{date.today()}.zip"
        download.save_as(target_path)

        print("Data downloaded successfully")

        browser.close()

