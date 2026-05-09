from playwright.sync_api import sync_playwright


class PlaywrightManager:

    def run(self):

        edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

        with sync_playwright() as p:

            browser = p.chromium.launch(
                executable_path=edge_path,
                headless=False
            )

            page = browser.new_page()

            page.goto("https://example.com")

            print(page.title())

            input("按回车关闭浏览器...")

            browser.close()