"""Объект страницы для теста JavaScript Alert."""
import logging
import allure
from time import sleep

from pages.base_page import BasePage
from config.settings import BASE_URL

logger = logging.getLogger(__name__)


class AlertPage(BasePage):
    """Объект страницы для http://uitestingplayground.com/alerts."""

    URL = f"{BASE_URL}/alerts"

    # Локаторы
    ALERT_BUTTON = "#alertButton"

    @allure.step("Открыть страницу с алертами")
    def open(self) -> None:
        """Открыть страницу с алертами."""
        logger.info(f"Открытие страницы: {self.URL}")
        self.navigate(self.URL)

    @allure.step("Нажать кнопку вызова алерта")
    def click_alert_button(self) -> None:
        """Нажать кнопку, вызывающую алерт."""
        logger.info(f"Клик по кнопке: {self.ALERT_BUTTON}")
        self.click(self.ALERT_BUTTON)



    @allure.step("Получить текст результата алерта")
    def handle_alert(self, accept: bool = True) -> str:
        """Обработать диалоговое окно JavaScript алерта.

        Args:
            accept: Если True, принять алерт, иначе отклонить

        Returns:
            Текст сообщения алерта
        """
        alert_text = None

        def handle_dialog(dialog):
            nonlocal alert_text
            alert_text = dialog.message
            logger.info(f"Перехвачен алерт с текстом: {alert_text}")
            sleep(1) # Небольшая пауза, чтобы пользователь мог увидеть алерт
            if accept:
                logger.info("Принятие (accept) алерта")
                dialog.accept()
            else:
                logger.info("Отклонение (dismiss) алерта")
                dialog.dismiss()

        self.page.on("dialog", handle_dialog)
        self.click_alert_button()
        return alert_text
