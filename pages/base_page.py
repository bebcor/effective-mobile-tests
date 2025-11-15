from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
import allure


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://www.effective-mobile.ru"
    
    def navigate(self) -> None:
        with allure.step(f"Переход на {self.base_url}"):
            try:
                self.page.goto(self.base_url, wait_until="networkidle", timeout=30000)
            except PlaywrightTimeoutError:
                allure.attach(
                    self.page.screenshot(),
                    name="navigation_timeout",
                    attachment_type=allure.attachment_type.PNG
                )
                raise
    
    def take_screenshot(self, name: str) -> None:
        screenshot = self.page.screenshot()
        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)
    