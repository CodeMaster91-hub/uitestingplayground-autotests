import allure
from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class VisibilityPage(BasePage):
    """Страница /visibility: кнопка Hide разными способами прячет остальные кнопки."""

    PATH = "/visibility"

    BUTTONS = {
        "Removed": "#removedButton",
        "Zero Width": "#zeroWidthButton",
        "Overlapped": "#overlappedButton",
        "Opacity 0": "#transparentButton",
        "Visibility Hidden": "#invisibleButton",
        "Display None": "#notdisplayedButton",
        "Offscreen": "#offscreenButton",
    }

    def __init__(self, page: Page):
        super().__init__(page)
        self.hide_button = page.locator("#hideButton")

    def button(self, name: str) -> Locator:
        return self.page.locator(self.BUTTONS[name])

    @allure.step("Нажать «Hide»")
    def click_hide(self) -> None:
        self.hide_button.click()

    @allure.step("Дождаться, что кнопку «{name}» перекрыл элемент {cover}")
    def wait_until_covered(self, name: str, cover: str) -> None:
        """Ждёт, пока в центре кнопки окажется элемент `cover`.

        Playwright считает перекрытый элемент видимым, поэтому проверяем
        через elementFromPoint. Ожидание падает по общему таймауту.
        """
        self.page.wait_for_function(
            """([selector, cover]) => {
                const r = document.querySelector(selector).getBoundingClientRect();
                const top = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
                return top !== null && top.matches(cover);
            }""",
            arg=[self.BUTTONS[name], cover],
        )
