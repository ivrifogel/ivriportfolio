from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_viewport_size({"width": 1280, "height": 800})

        # Load local index.html
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # 0. Verify Hero Image Source
        hero_img = page.locator('header img').first
        src = hero_img.get_attribute('src')
        print(f"Hero Image Src: {src}")
        assert "drive.usercontent.google.com" in src
        page.wait_for_timeout(1000) # Wait for fade-in
        page.screenshot(path="verification/hero.png")
        print("Hero screenshot taken.")

        # 1. Verify Header Text is White (Initial)
        nav = page.locator('#main-nav')
        # We expect mix-blend-difference text-white
        class_attr = nav.get_attribute('class')
        print(f"Nav classes: {class_attr}")
        assert "text-white" in class_attr

        # Verify Nav Info is visible and white (no opacity-80 on p)
        nav_info_p = nav.locator('#nav-info p').first
        p_classes = nav_info_p.get_attribute('class')
        print(f"Nav Info P classes: {p_classes}")
        assert "opacity-80" not in p_classes

        # 2. Verify Latest Works Hover
        # Scroll to section first
        works_section = page.locator('h2', has_text="Latest").first
        works_section.scroll_into_view_if_needed()

        # Hover over first item
        item = page.locator('.group.cursor-pointer').first
        item.hover()
        page.wait_for_timeout(1000) # Wait for transition
        page.screenshot(path="verification/hover_work.png")
        print("Hover screenshot taken.")

        # 3. Verify Stats
        # We changed the selector from grid to flex
        stats = page.locator('h3.slashed-zero').first
        stats.scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        page.screenshot(path="verification/stats.png")
        print("Stats screenshot taken.")

        # 4. Verify Services (Dark Mode)
        # Use a filter to find the section containing "Services" text and the specific background color logic visually
        services_heading = page.locator('h2', has_text="Services").first
        services_heading.scroll_into_view_if_needed()
        page.wait_for_timeout(500)

        # Capture the area around the services list
        page.screenshot(path="verification/services.png")
        print("Services screenshot taken.")

        # 5. Verify Subpage (Projects)
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/projects/index.html")

        # Check Footer Marquee Text
        footer_text = page.locator('.animate-marquee-text').first
        assert "Ivri Fogel STUDIO" in footer_text.inner_text()
        print("Projects page footer verified.")

        browser.close()

if __name__ == '__main__':
    run()
