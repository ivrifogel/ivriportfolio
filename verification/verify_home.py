from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load local index.html
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # 1. Verify Title change
        title = page.title()
        print(f"Page Title: {title}")
        assert "Ivri Fogel" in title

        # 2. Verify Hero Text
        hero_text = page.locator('h1.text-huge').text_content()
        print(f"Hero Text: {hero_text}")
        assert "Ivri Fogel" in hero_text

        # 3. Verify Nav Branding
        nav_text = page.locator('#main-nav').text_content()
        assert "Ivri Fogel" in nav_text

        # 4. Open Menu
        page.click('#menu-btn')
        page.wait_for_timeout(1000) # Wait for animation

        # Screenshot Menu Open
        page.screenshot(path="verification/menu_open.png")
        print("Menu screenshot taken.")

        # Check if overlay is active
        overlay_class = page.get_attribute('#menu-overlay', 'class')
        print(f"Overlay classes: {overlay_class}")
        assert "active" in overlay_class

        browser.close()

if __name__ == '__main__':
    run()
