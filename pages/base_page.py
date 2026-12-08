

import logging
import allure
from playwright.sync_api import Page, expect
from config.settings import DEFAULT_TIMEOUT

logger = logging.getLogger(__name__)


class BasePage:
    """Базовый класс для всех объектов страниц (Page Objects)."""

    def __init__(self, page: Page):
        """Инициализация базовой страницы с объектом страницы Playwright.

        Args:
            page: Экземпляр страницы Playwright
        """
        self.page = page
        self.page.set_default_timeout(DEFAULT_TIMEOUT)

    @allure.step("Перейти по URL: {url}")
    def navigate(self, url: str) -> None:
        """Переход по указанному URL.

        Args:
            url: URL для перехода
        """
        logger.info(f"Переход по URL: {url}")
        self.page.goto(url)

    @allure.step("Кликнуть по элементу: {locator}")
    def click(self, locator: str) -> None:
        """Клик по элементу по локатору.

        Args:
            locator: CSS-селектор или другой локатор
        """
        logger.info(f"Клик по элементу: {locator}")
        self.page.locator(locator).click()

    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def fill(self, locator: str, text: str) -> None:
        """Заполнение поля ввода текстом.

        Args:
            locator: CSS-селектор или другой локатор
            text: Текст для ввода
        """
        logger.info(f"Ввод текста '{text}' в поле: {locator}")
        self.page.locator(locator).fill(text)

    def get_text(self, locator: str) -> str:
        """Получение текстового содержимого элемента.

        Args:
            locator: CSS-селектор или другой локатор

        Returns:
            Текстовое содержимое элемента
        """
        text = self.page.locator(locator).text_content()
        logger.debug(f"Получен текст из {locator}: {text}")
        return text

    def is_visible(self, locator: str) -> bool:
        """Проверка видимости элемента.

        Args:
            locator: CSS-селектор или другой локатор

        Returns:
            True, если элемент видим, иначе False
        """
        visible = self.page.locator(locator).is_visible()
        logger.debug(f"Элемент {locator} видим: {visible}")
        return visible

    @allure.step("Ожидание состояния {state} для элемента: {locator}")
    def wait_for_element(self, locator: str, state: str = "visible") -> None:
        """Ожидание достижения элементом указанного состояния.

        Args:
            locator: CSS-селектор или другой локатор
            state: Состояние элемента для ожидания (visible, hidden, attached, detached)
        """
        logger.info(f"Ожидание состояния {state} для элемента: {locator}")
        self.page.locator(locator).wait_for(state=state)

    def get_element(self, locator: str):
        """Получение элемента по локатору.

        Args:
            locator: CSS-селектор или другой локатор

        Returns:
            Объект Locator Playwright
        """
        return self.page.locator(locator)
