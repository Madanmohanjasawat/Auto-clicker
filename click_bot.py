from playwright.sync_api import sync_playwright

URL = "https://example.com"          # Replace with your target website
BUTTON_SELECTOR = "#submit-button"   # Paste your copied CSS selector here

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    try:
        ip_check = page.request.get("https://api.ipify.org").text()
        print("Using GitHub IP:", ip_check)

        page.goto(URL, timeout=30000)
        page.click(BUTTON_SELECTOR)
        print("Clicked successfully!")
    except Exception as e:
        print("Failed:", e)
        raise
    finally:
        context.close()
        browser.close()
