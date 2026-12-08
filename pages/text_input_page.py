import allure
from playwright.sync_api import Page

from pages.base_page import BasePage


class TextInputPage(BasePage):
    """Страница /textinput: кнопка получает имя, введённое в поле."""

    PATH = "/textinput"

    def __init__(self, page: Page):
        super().__init__(page)
        self.name_input = page.locator("#newButtonName")
        self.update_button = page.locator("#updatingButton")

    @allure.step("Ввести имя кнопки «{name}»")
    def enter_button_name(self, name: str) -> None:
        self.name_input.fill(name)

    @allure.step("Нажать кнопку")
    def click_update_button(self) -> None:
        self.update_button.click()
