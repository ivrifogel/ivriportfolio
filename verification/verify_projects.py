from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the local index.html file
        # Get absolute path
        cwd = os.getcwd()
        file_path = f"file://{cwd}/index.html"

        print(f"Loading {file_path}")
        page.goto(file_path)

        # Wait for the projects section to be visible
        # We target the specific section id
        projects_section = page.locator("#projects")
        projects_section.scroll_into_view_if_needed()

        # Wait a bit for any 'reveal' animations to settle (CSS transition 0.8s)
        page.wait_for_timeout(1000)

        # Take a screenshot of the Projects section
        projects_section.screenshot(path="verification/projects_verification.png")
        print("Screenshot saved to verification/projects_verification.png")

        browser.close()

if __name__ == "__main__":
    run()
