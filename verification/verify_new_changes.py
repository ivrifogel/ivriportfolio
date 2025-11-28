from playwright.sync_api import sync_playwright
import os

def verify_changes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Verify index.html
        print("Verifying index.html...")
        page.goto(f"file://{os.getcwd()}/index.html")
        page.set_viewport_size({"width": 1920, "height": 1080})

        # Check Hero Image
        hero_img = page.locator("header img.absolute")
        src = hero_img.get_attribute("src")
        print(f"Hero image src: {src}")
        assert "assets/images/NZD-Portfolio-Hero-S.jpg" in src

        # Take screenshot of Hero
        page.screenshot(path="verification/hero_new.png")
        print("Hero screenshot saved to verification/hero_new.png")

        # Scroll down to check if scroll works (Lenis) and if header changes
        page.evaluate("window.scrollTo(0, 1000)")
        page.wait_for_timeout(3000) # Wait for lenis smooth scroll
        page.screenshot(path="verification/scrolled_new.png")

        # Verify projects.html
        print("Verifying projects.html...")
        page.goto(f"file://{os.getcwd()}/projects.html")
        page.wait_for_timeout(1000)
        page.screenshot(path="verification/projects_new.png")

        # Check for cursor dot presence
        cursor = page.locator("#cursor-dot")
        if cursor.count() > 0:
            print("Cursor dot found on projects.html")
        else:
            print("Cursor dot NOT found on projects.html")

        # Verify Voltara (Sample Project Page)
        print("Verifying voltara.html...")
        page.goto(f"file://{os.getcwd()}/voltara.html")
        page.wait_for_timeout(1000)
        page.screenshot(path="verification/voltara_new.png")

        # Verify 404 (Sample Standardized Page)
        print("Verifying 404.html...")
        page.goto(f"file://{os.getcwd()}/404.html")
        page.wait_for_timeout(1000)
        page.screenshot(path="verification/404_new.png")

        browser.close()

if __name__ == "__main__":
    verify_changes()
