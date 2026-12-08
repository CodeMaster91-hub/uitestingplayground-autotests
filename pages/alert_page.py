import allure
from playwright.sync_api import Dialog, Page

from pages.base_page import BasePage


class AlertPage(BasePage):
    """Страница /alerts: кнопки, вызывающие alert, confirm и prompt."""

    PATH = "/alerts"

    def __init__(self, page: Page):
        super().__init__(page)
        self.alert_button = page.locator("#alertButton")

    @allure.step("Нажать «Alert» и принять диалог")
    def accept_alert(self) -> str:
        """Нажимает кнопку, принимает появившийся alert и возвращает его текст."""
        messages: list[str] = []

        def accept(dialog: Dialog) -> None:
            messages.append(dialog.message)
            dialog.accept()

        # once: обработчик снимается после первого диалога и не копится между вызовами.
        self.page.once("dialog", accept)
        self.alert_button.click()
        if not messages:
            raise AssertionError("После нажатия кнопки alert не появился")
        return messages[0]
