from pathlib import Path
from playwright.sync_api import sync_playwright
from datetime import date

download_directory = Path("Data")

def get_imdb_data():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page(accept_downloads=True)

        print("Starting imdb website")

        page.goto("https://www.imdb.com/user/ur154042339/ratings/")
        page.wait_for_timeout(2000)
        page.mouse.move(100, 100)
        page.click("text=Fazer login")
        page.wait_for_selector("text=Sign in")
        page.click("text=Sign in with IMDB")
        page.wait_for_selector("form")
        page.wait_for_timeout(2000)
        page.mouse.move(100, 100)
        page.fill("input[name='email']", "luis.silvareal77@gmail.com")
        page.wait_for_timeout(2000)
        page.fill("input[name='password']", "123qwe45")
        page.wait_for_timeout(2000)
        page.press("input[name='password']", "Enter")
        page.wait_for_timeout(5000)
        first_ready_button = page.locator("text=Ready").first
        first_ready_button.click()

        download = page.wait_for_event("download")
        target_path = download_directory / f"imdb_data.csv"
        download.save_as(target_path)

get_imdb_data()