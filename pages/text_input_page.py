

import logging
import allure
from pages.base_page import BasePage
from config.settings import BASE_URL

logger = logging.getLogger(__name__)


class TextInputPage(BasePage):
    """Объект страницы для http://uitestingplayground.com/textinput."""

    URL = f"{BASE_URL}/textinput"

    # Локаторы
    INPUT_FIELD = "#newButtonName"
    UPDATE_BUTTON = "#updatingButton"

    @allure.step("Открыть страницу ввода текста")
    def open(self) -> None:
        """Открыть страницу ввода текста."""
        logger.info(f"Открытие страницы ввода текста: {self.URL}")
        self.navigate(self.URL)

    @allure.step("Ввести имя кнопки: {name}")
    def enter_button_name(self, name: str) -> None:
        """Ввести новое имя кнопки в поле ввода.

        Args:
            name: Новое имя кнопки
        """
        logger.info(f"Ввод имени кнопки: {name}")
        self.fill(self.INPUT_FIELD, name)

    @allure.step("Нажать кнопку обновления и проверить изменение названия на '{expected_name}'")
    def click_update_button(self, expected_name: str = None) -> None:
        """Нажать кнопку обновления.

        Args:
            expected_name: Ожидаемое имя кнопки после обновления (опционально)
        """
        logger.info("Нажатие кнопки обновления")
        self.click(self.UPDATE_BUTTON)
        
        if expected_name is not None:
            logger.info(f"Проверка, что название кнопки изменилось на: {expected_name}")
            from playwright.sync_api import expect
            expect(self.page.locator(self.UPDATE_BUTTON)).to_have_text(expected_name)

    @allure.step("Получить текст кнопки")
    def get_button_text(self) -> str:
        """Получить текст кнопки обновления.

        Returns:
            Текст кнопки
        """
        text = self.get_text(self.UPDATE_BUTTON)
        logger.info(f"Текст кнопки: {text}")
        return text
