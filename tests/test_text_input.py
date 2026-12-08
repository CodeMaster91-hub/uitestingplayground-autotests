import allure
import pytest
from playwright.sync_api import Page, expect

from pages.text_input_page import TextInputPage


@allure.epic("Веб-интерфейс")
@allure.feature("Ввод текста")
@allure.title("Кнопка получает введённое имя: {name}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "name",
    [
        "New Button Name",
        "Test Button",
        pytest.param("!@#$%^&*()_+-=[]{}|;:',.<>?/", id="special-characters"),
    ],
)
def test_button_takes_entered_name(page: Page, name: str):
    text_input = TextInputPage(page)
    text_input.open()

    text_input.enter_button_name(name)
    text_input.click_update_button()

    expect(text_input.update_button).to_have_text(name)


@allure.epic("Веб-интерфейс")
@allure.feature("Ввод текста")
@allure.title("Пустое имя не меняет текст кнопки")
@allure.severity(allure.severity_level.MINOR)
def test_empty_name_keeps_button_text(page: Page):
    text_input = TextInputPage(page)
    text_input.open()
    initial_text = text_input.update_button.inner_text()

    text_input.click_update_button()

    expect(text_input.update_button).to_have_text(initial_text)
