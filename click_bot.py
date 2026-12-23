from playwright.sync_api import sync_playwright

URL = "https://asiafilm.org/4/51404702e52bc1050240ba2309fcab16"
BUTTON_TEXT = "Accept"  # Change this to the exact text on the button you want to click

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    )
    page = context.new_page()

    try:
        ip_check = page.request.get("https://api.ipify.org").text()
        print("Using GitHub IP:", ip_check)

        response = page.goto(URL, timeout=30000, wait_until="domcontentloaded")
        print("HTTP status:", response.status if response else "None")

        # Give JS redirects and popups 5 seconds to load
        page.wait_for_timeout(5000)

        print("Final URL:", page.url)
        print("Page title:", page.title())
        try:
            print("Visible text preview:", page.inner_text("body")[:500])
        except Exception as e:
            print("Could not read body text:", e)

        page.get_by_text(BUTTON_TEXT, exact=False).first.click(timeout=15000)
        print("Clicked successfully!")
    except Exception as e:
        print("Failed:", e)
        raise
    finally:
        context.close()
        browser.close()
