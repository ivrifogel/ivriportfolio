from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load local index.html
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # 1. Verify Initial Header State (Transparent / White Text)
        nav = page.locator('#main-nav')
        initial_classes = nav.get_attribute('class')
        print(f"Initial Nav Classes: {initial_classes}")
        assert "mix-blend-difference" in initial_classes
        assert "bg-white" not in initial_classes

        # 2. Scroll past hero (assume hero is > 800px)
        page.evaluate("window.scrollTo(0, 1500)")
        page.wait_for_timeout(500) # Wait for event/anim

        # 3. Verify Scrolled Header State (White BG / Black Text)
        scrolled_classes = nav.get_attribute('class')
        print(f"Scrolled Nav Classes: {scrolled_classes}")
        assert "bg-white" in scrolled_classes
        assert "text-black" in scrolled_classes

        # Take Screenshot
        page.screenshot(path="verification/scrolled_nav.png")
        print("Screenshot taken.")

        browser.close()

if __name__ == '__main__':
    run()
