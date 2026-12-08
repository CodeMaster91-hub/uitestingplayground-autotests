
import pytest
import allure
import logging
from playwright.sync_api import Page
from pages.text_input_page import TextInputPage

logger = logging.getLogger(__name__)


@allure.epic("Веб-интерфейс")
@allure.feature("Ввод текста")
@allure.story("Обновление кнопки")
@allure.title("Тест обновления имени кнопки: {button_name}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("button_name", [
    "New Button Name",
    "Test Button",
    "Updated Text",
])
def test_text_input_updates_button(page: Page, button_name: str):
    """Тест того, что ввод текста в поле ввода обновляет текст кнопки.

    Args:
        page: Фикстура страницы Playwright
        button_name: Имя кнопки для ввода в поле
    """
    logger.info(f"Запуск теста test_text_input_updates_button с именем: {button_name}")
    text_input_page = TextInputPage(page)
    text_input_page.open()

    # Ввести имя кнопки
    text_input_page.enter_button_name(button_name)

    # Нажать кнопку обновления и проверить результат
    text_input_page.click_update_button(button_name)

    # Дополнительная проверка через Page Object (для Allure)
    with allure.step(f"Убедиться, что текст кнопки действительно равен '{button_name}'"):
        actual_text = text_input_page.get_button_text()
        assert actual_text == button_name, f"Ожидался текст кнопки '{button_name}', но получен '{actual_text}'"
    
    logger.info(f"Тест для {button_name} успешно завершен")


@allure.epic("Веб-интерфейс")
@allure.feature("Ввод текста")
@allure.story("Обновление кнопки")
@allure.title("Тест пустого ввода")
@allure.severity(allure.severity_level.MINOR)
def test_text_input_empty_value(page: Page):
    """Тест поведения кнопки при отправке пустого значения.

    Args:
        page: Фикстура страницы Playwright
    """
    logger.info("Запуск теста test_text_input_empty_value")
    text_input_page = TextInputPage(page)
    text_input_page.open()

    # Получить начальный текст кнопки
    initial_text = text_input_page.get_button_text()

    # Нажать кнопку обновления без ввода текста и проверить, что текст остался прежним
    text_input_page.click_update_button(initial_text)

    # Проверить, что текст кнопки остался прежним
    with allure.step(f"Проверить, что текст кнопки остался '{initial_text}'"):
        updated_text = text_input_page.get_button_text()
        assert updated_text == initial_text, f"Ожидалось, что текст кнопки останется '{initial_text}', но получен '{updated_text}'"
    
    logger.info("Тест test_text_input_empty_value успешно завершен")


@allure.epic("Веб-интерфейс")
@allure.feature("Ввод текста")
@allure.story("Обновление кнопки")
@allure.title("Тест ввода специальных символов")
@allure.severity(allure.severity_level.NORMAL)
def test_text_input_special_characters(page: Page):
    """Тест ввода текста со специальными символами.

    Args:
        page: Фикстура страницы Playwright
    """
    special_text = "!@#$%^&*()_+-=[]{}|;:',.<>?/"
    logger.info(f"Запуск теста test_text_input_special_characters с текстом: {special_text}")
    text_input_page = TextInputPage(page)
    text_input_page.open()

    text_input_page.enter_button_name(special_text)
    text_input_page.click_update_button(special_text)

    with allure.step(f"Проверить, что текст кнопки равен '{special_text}'"):
        actual_text = text_input_page.get_button_text()
        assert actual_text == special_text, f"Ожидалось '{special_text}', но получено '{actual_text}'"
    
    logger.info("Тест test_text_input_special_characters успешно завершен")
