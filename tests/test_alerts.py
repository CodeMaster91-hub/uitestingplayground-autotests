import allure
import pytest
from playwright.sync_api import Page

from pages.alert_page import AlertPage


@allure.epic("Веб-интерфейс")
@allure.feature("Алерты")
@allure.title("Alert показывает ожидаемый текст")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
def test_alert_message(page: Page):
    alert_page = AlertPage(page)
    alert_page.open()

    message = alert_page.accept_alert()

    assert message == "Today is a working day.\nOr less likely a holiday."
