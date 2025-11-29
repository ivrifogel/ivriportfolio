from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={'width': 1280, 'height': 800})

        # Load the local index.html file
        # Ensure we use absolute path
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Take a screenshot of the top (Hero + Header)
        page.screenshot(path="verification/hero_header_top.png")

        # Scroll down to trigger header change and see Latest Works
        page.mouse.wheel(0, 1000)
        page.wait_for_timeout(2000) # Wait for scroll and animation
        page.screenshot(path="verification/scrolled_header.png")

        # Scroll to Latest Works
        # Use a selector or just scroll more
        page.mouse.wheel(0, 1000)
        page.wait_for_timeout(1000)
        page.screenshot(path="verification/latest_works.png")

        browser.close()

if __name__ == "__main__":
    run()
