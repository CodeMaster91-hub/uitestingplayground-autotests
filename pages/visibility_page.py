"""Объект страницы для теста видимости (Visibility)."""
import logging
import allure

from pages.base_page import BasePage
from config.settings import BASE_URL

logger = logging.getLogger(__name__)


class VisibilityPage(BasePage):
    """Объект страницы для http://uitestingplayground.com/visibility."""

    URL = f"{BASE_URL}/visibility"

    # Локаторы
    HIDE_BUTTON = "#hideButton"
    REMOVED_BUTTON = "#removedButton"
    ZERO_WIDTH_BUTTON = "#zeroWidthButton"
    OVERLAPPED_BUTTON = "#overlappedButton"
    OPACITY_BUTTON = "#transparentButton"
    INVISIBLE_BUTTON = "#invisibleButton"
    NOT_DISPLAYED_BUTTON = "#notdisplayedButton"
    OFFSCREEN_BUTTON = "#offscreenButton"

    @allure.step("Открыть страницу видимости")
    def open(self) -> None:
        """Открыть страницу видимости."""
        logger.info(f"Открытие страницы видимости: {self.URL}")
        self.navigate(self.URL)

    @allure.step("Нажать кнопку 'Hide'")
    def click_hide_button(self) -> None:
        """Нажать кнопку скрытия, чтобы скрыть остальные кнопки."""
        logger.info("Нажатие кнопки Hide")
        self.click(self.HIDE_BUTTON)

    # --- Универсальные проверки и утилиты ---
    def _get_computed_style(self, locator: str, prop: str) -> str:
        """Получить значение свойства из getComputedStyle у элемента.

        Args:
            locator: CSS-селектор
            prop: Имя CSS-свойства (например, "backgroundColor")

        Returns:
            Строковое значение свойства
        """
        return self.get_element(locator).evaluate(
            "(el, prop) => getComputedStyle(el)[prop]", prop
        )

    def _has_white_background(self, locator: str) -> bool:
        """Проверить, что фоновый цвет элемента белый.

        Учитываем возможные форматы: rgb(255, 255, 255) или rgba(255, 255, 255, 1).
        """
        try:
            bg = self._get_computed_style(locator, "backgroundColor").replace(" ", "").lower()
        except Exception:
            return False
        return bg.startswith("rgb(255,255,255)") or bg.startswith("rgba(255,255,255,1)") or bg == "white"

    # --- Конкретные проверки видимости ---
    @allure.step("Проверить видимость кнопки 'Removed'")
    def is_removed_button_visible(self) -> bool:
        """Проверить, видима ли удаленная (removed) кнопка.

        Returns:
            True, если видима, иначе False
        """
        return self.is_visible(self.REMOVED_BUTTON)

    @allure.step("Проверить видимость кнопки 'Zero Width'")
    def is_zero_width_button_visible(self) -> bool:
        """Проверить, видима ли кнопка с нулевой шириной.

        Returns:
            True, если видима, иначе False
        """
        return self.is_visible(self.ZERO_WIDTH_BUTTON)

    @allure.step("Проверить видимость кнопки 'Overlapped'")
    def is_overlapped_button_visible(self) -> bool:
        """Проверить, видима ли перекрытая (overlapped) кнопка.

        Returns:
            True, если видима, иначе False
        """
        return self.is_visible(self.OVERLAPPED_BUTTON)

    @allure.step("Проверить, перекрыта ли кнопка 'Overlapped' визуально")
    def is_overlapped_button_hidden_visually(self) -> bool:
        """Проверить, что перекрытая кнопка визуально недоступна (перекрыта другим элементом).

        Критерий: элемент под центральной точкой кнопки в дереве hit-test — не сама кнопка.
        """
        locator = self.get_element(self.OVERLAPPED_BUTTON)
        try:
            return locator.evaluate(
                "el => {\n"
                "  const r = el.getBoundingClientRect();\n"
                "  const cx = Math.floor(r.left + r.width/2);\n"
                "  const cy = Math.floor(r.top + r.height/2);\n"
                "  const topEl = document.elementFromPoint(cx, cy);\n"
                "  return topEl !== el;\n"
                "}"
            )
        except Exception:
            return False

    @allure.step("Проверить видимость кнопки 'Opacity'")
    def is_opacity_button_visible(self) -> bool:
        """Проверить, видима ли кнопка с прозрачностью (opacity).

        Returns:
            True, если видима, иначе False
        """
        return self.is_visible(self.OPACITY_BUTTON)

    @allure.step("Проверить, полностью ли прозрачна кнопка 'Opacity'")
    def is_opacity_button_fully_transparent(self) -> bool:
        """Проверить, что у кнопки прозрачность 0 (полностью прозрачна)."""
        try:
            opacity = self._get_computed_style(self.OPACITY_BUTTON, "opacity")
            return str(opacity).strip() in {"0", "0.0"}
        except Exception:
            return False

    @allure.step("Проверить видимость кнопки 'Invisible'")
    def is_invisible_button_visible(self) -> bool:
        """Проверить, видима ли невидимая (invisible) кнопка.

        Returns:
            True, если видима, иначе False
        """
        return self.is_visible(self.INVISIBLE_BUTTON)

    @allure.step("Проверить видимость кнопки 'Not Displayed'")
    def is_not_displayed_button_visible(self) -> bool:
        """Проверить, видима ли неотображаемая (not displayed) кнопка.

        Returns:
            True, если видима, иначе False
        """
        return self.is_visible(self.NOT_DISPLAYED_BUTTON)

    @allure.step("Проверить видимость кнопки 'Offscreen'")
    def is_offscreen_button_visible(self) -> bool:
        """Проверить, видима ли кнопка за пределами экрана (offscreen).

        Returns:
            True, если видима, иначе False
        """
        return self.is_visible(self.OFFSCREEN_BUTTON)

    @allure.step("Проверить, находится ли кнопка 'Offscreen' за пределами экрана")
    def is_offscreen_button_out_of_viewport(self) -> bool:
        """Проверить, что кнопка вынесена за пределы видимой области (offscreen).

        Критерий: прямоугольник элемента полностью за границами viewport.
        """
        locator = self.get_element(self.OFFSCREEN_BUTTON)
        try:
            return locator.evaluate(
                "el => {\n"
                "  const r = el.getBoundingClientRect();\n"
                "  const vw = window.innerWidth;\n"
                "  const vh = window.innerHeight;\n"
                "  return (r.right < 0) || (r.bottom < 0) || (r.left > vw) || (r.top > vh);\n"
                "}"
            )
        except Exception:
            return False
