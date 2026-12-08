
import pytest
import allure
import logging
from playwright.sync_api import Page
from pages.alert_page import AlertPage

logger = logging.getLogger(__name__)


@allure.epic("Веб-интерфейс")
@allure.feature("Алерты")
@allure.story("Проверка сообщений")
@allure.title("Тест сообщения в алерте")
@allure.description("Этот тест проверяет, что алерт показывает правильный текст")
@allure.severity(allure.severity_level.CRITICAL)
def test_alert_message(page: Page):
    alert_page = AlertPage(page)

    # 1. Перейти на сайт
    logger.info("Запуск теста test_alert_message")
    alert_page.open()

    # 2-3. Обработать алерт и получить его текст при клике на кнопку
    expected_text = "Today is a working day.\nOr less likely a holiday."
    
    with allure.step(f"Проверить, что текст алерта равен: {repr(expected_text)}"):
        actual_text = alert_page.handle_alert(accept=True)
        logger.info(f"Получен текст алерта: {repr(actual_text)}")
        
        assert actual_text == expected_text, f"Ожидался текст {repr(expected_text)}, но получен {repr(actual_text)}"
    
    logger.info("Тест test_alert_message успешно завершен")



