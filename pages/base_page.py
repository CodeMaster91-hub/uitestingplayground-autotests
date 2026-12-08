import allure
from playwright.sync_api import Page


class BasePage:
    """Базовый Page Object: страница знает свой путь относительно base_url."""

    PATH = "/"

    def __init__(self, page: Page):
        self.page = page

    def open(self) -> None:
        with allure.step(f"Открыть страницу {self.PATH}"):
            self.page.goto(self.PATH)
