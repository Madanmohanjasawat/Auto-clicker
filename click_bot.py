import os
from playwright.sync_api import sync_playwright

URL = "https://asiafilm.org/4/51404702e52bc1050240ba2309fcab16"
BUTTON_TEXT = "Accept"

proxy_user = os.environ.get("PROXY_USER")
proxy_pass = os.environ.get("PROXY_PASS")
proxy = (
    {
        "server": "http://p.webshare.io:80",
        "username": proxy_user,
        "password": proxy_pass,
    }
    if proxy_user and proxy_pass
    else None
)

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"],
    )
    context = browser.new_context(
        proxy=proxy,
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        viewport={"width": 1366, "height": 768},
        locale="en-US",
    )
    context.add_init_script(
        "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    )
    page = context.new_page()

    try:
        ip_check = page.request.get("https://api.ipify.org").text()
        print("Using IP:", ip_check)

        response = page.goto(URL, timeout=30000, wait_until="domcontentloaded")
        print("HTTP status:", response.status if response else "None")

        page.wait_for_timeout(5000)

        print("Final URL:", page.url)
        print("Page title:", page.title())
        print("Raw HTML preview:", page.content()[:1000])

        page.get_by_text(BUTTON_TEXT, exact=False).first.click(timeout=15000)
        print("Clicked successfully!")
    except Exception as e:
        print("Failed:", e)
        raise
    finally:
        context.close()
        browser.close()
