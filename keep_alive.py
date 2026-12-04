import os
from playwright.sync_api import sync_playwright

URL = os.environ["APP_URL"]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(URL, timeout=60000)

    try:
        btn = page.get_by_text("Yes, get this app back up!")
        if btn.is_visible(timeout=10000):
            btn.click()
            print("App was asleep, woke it up")
    except Exception:
        print("App was already awake")

    page.wait_for_timeout(20000)
    browser.close()
