from playwright.sync_api import sync_playwright

URL = "https://asiafilm.org/4/51404702e52bc1050240ba2309fcab16"          # Replace with your target website
BUTTON_SELECTOR = "#cdk-overlay-0 > xm-modal > div > div.modal.z-10.fixed.focus\:outline-none.modal-open > xm-cookie-modal-main > div > xm-modal-body > section > div > p"   # Paste your copied CSS selector here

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
