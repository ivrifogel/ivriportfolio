
import os
from playwright.sync_api import sync_playwright

def verify_theme():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Load local index.html
        page.goto(f"file://{os.path.abspath('index.html')}")

        # 1. Check Main Background (White)
        bg_color = page.evaluate("window.getComputedStyle(document.body).backgroundColor")
        print(f"Body Background Color: {bg_color}")

        if bg_color != 'rgb(255, 255, 255)':
            print("ERROR: Body background is not white!")
        else:
            print("SUCCESS: Body background is white.")

        page.screenshot(path="verification_home_white.png")

        # 2. Open Menu and Check Overlay (Black)
        page.click('.menu-trigger')
        page.wait_for_timeout(1000) # Wait for transition

        overlay_bg = page.evaluate("window.getComputedStyle(document.querySelector('.menu-overlay')).backgroundColor")
        print(f"Menu Overlay Background Color: {overlay_bg}")

        if overlay_bg != 'rgb(0, 0, 0)':
             print("ERROR: Menu overlay is not black!")
        else:
             print("SUCCESS: Menu overlay is black.")

        page.screenshot(path="verification_menu_dark.png")

        browser.close()

if __name__ == "__main__":
    verify_theme()
