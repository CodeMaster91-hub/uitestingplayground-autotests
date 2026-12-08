"""Тесты для функциональности видимости элементов."""

import pytest
import allure
import logging
from playwright.sync_api import Page
from pages.visibility_page import VisibilityPage

logger = logging.getLogger(__name__)


@allure.epic("Веб-интерфейс")
@allure.feature("Видимость")
@allure.story("Начальное состояние")
@allure.title("Проверка видимости кнопок до скрытия")
@allure.description("Тест проверяет, что все кнопки видимы при загрузке страницы")
@allure.severity(allure.severity_level.NORMAL)
def test_buttons_visible_before_hide(page: Page):
    """Тест того, что все кнопки видимы до нажатия кнопки скрытия.

    Args:
        page: Фикстура страницы Playwright
    """
    logger.info("Запуск теста test_buttons_visible_before_hide")
    visibility_page = VisibilityPage(page)
    visibility_page.open()

    # Проверить, что все кнопки изначально видимы
    with allure.step("Проверить начальную видимость всех кнопок"):
        assert visibility_page.is_removed_button_visible(), "Кнопка 'Removed' должна быть видима"
        assert visibility_page.is_zero_width_button_visible(), "Кнопка 'Zero Width' должна быть видима"
        assert visibility_page.is_overlapped_button_visible(), "Кнопка 'Overlapped' должна быть видима"
        assert visibility_page.is_opacity_button_visible(), "Кнопка 'Opacity' должна быть видима"
        assert visibility_page.is_invisible_button_visible(), "Кнопка 'Invisible' должна быть видима"
        assert visibility_page.is_not_displayed_button_visible(), "Кнопка 'Not Displayed' должна быть видима"
        assert visibility_page.is_offscreen_button_visible(), "Кнопка 'Offscreen' должна быть видима"
    
    logger.info("Тест test_buttons_visible_before_hide успешно завершен")


@allure.epic("Веб-интерфейс")
@allure.feature("Видимость")
@allure.story("Скрытие элементов")
@allure.title("Проверка скрытия кнопок после нажатия Hide")
@allure.description("Тест проверяет, что кнопки скрываются после нажатия на кнопку Hide")
@allure.severity(allure.severity_level.CRITICAL)
def test_buttons_hidden_after_hide(page: Page):
    """Тест того, что кнопки «пропадают» после нажатия Hide.

    Для некоторых кнопок фактическое «исчезновение» реализовано сменой стиля
    (например, белый фон), а не реальной невидимостью по мнению Playwright.
    Поэтому для Overlapped/Opacity/Offscreen проверяем белый фон.

    Args:
        page: Фикстура страницы Playwright
    """
    logger.info("Запуск теста test_buttons_hidden_after_hide")
    visibility_page = VisibilityPage(page)
    visibility_page.open()

    # Нажать кнопку скрытия
    visibility_page.click_hide_button()

    # Проверки «исчезновения»
    with allure.step("Проверить, что кнопки скрыты после нажатия Hide"):
        assert not visibility_page.is_removed_button_visible(), "Кнопка 'Removed' не должна быть видима"
        assert not visibility_page.is_zero_width_button_visible(), "Кнопка 'Zero Width' не должна быть видима"

        # Эти элементы визуально пропадают за счет специфического поведения
        assert visibility_page.is_overlapped_button_hidden_visually() or not visibility_page.is_overlapped_button_visible(), "Кнопка 'Overlapped' должна быть перекрыта (визуально скрыта) или невидима"
        assert visibility_page.is_opacity_button_fully_transparent() or not visibility_page.is_opacity_button_visible(), "Кнопка 'Opacity' должна стать полностью прозрачной или быть невидимой"

        assert not visibility_page.is_invisible_button_visible(), "Кнопка 'Invisible' не должна быть видима"
        assert not visibility_page.is_not_displayed_button_visible(), "Кнопка 'Not Displayed' не должна быть видима"

        # Offscreen — элемент уходит за пределы viewport
        assert visibility_page.is_offscreen_button_out_of_viewport() or not visibility_page.is_offscreen_button_visible(), "Кнопка 'Offscreen' должна быть за пределами экрана или невидимой"
    
    logger.info("Тест test_buttons_hidden_after_hide успешно завершен")


@allure.epic("Веб-интерфейс")
@allure.feature("Видимость")
@allure.story("Скрытие элементов (параметризованный)")
@allure.title("Проверка видимости отдельной кнопки: {button_name}")
@pytest.mark.parametrize("button_check_method,button_name,alt_after_hide_method", [
    ("is_removed_button_visible", "Кнопка 'Removed'", None),
    ("is_zero_width_button_visible", "Кнопка 'Zero Width'", None),
    ("is_overlapped_button_visible", "Кнопка 'Overlapped'", "is_overlapped_button_hidden_visually"),
    ("is_opacity_button_visible", "Кнопка 'Opacity'", "is_opacity_button_fully_transparent"),
    ("is_invisible_button_visible", "Кнопка 'Invisible'", None),
    ("is_not_displayed_button_visible", "Кнопка 'Not Displayed'", None),
    ("is_offscreen_button_visible", "Кнопка 'Offscreen'", "is_offscreen_button_out_of_viewport"),
])
def test_individual_button_visibility(page: Page, button_check_method: str, button_name: str, alt_after_hide_method: str | None):
    """Тест видимости/визуального исчезновения отдельных кнопок после скрытия.

    Для Overlapped/Opacity/Offscreen допускаем альтернативный критерий — белый фон.

    Args:
        page: Фикстура страницы Playwright
        button_check_method: Имя метода для проверки видимости кнопки
        button_name: Имя кнопки для сообщения в проверке
        alt_after_hide_method: Альтернативная проверка условия «визуального исчезновения» (если применимо)
    """
    logger.info(f"Запуск теста test_individual_button_visibility для {button_name}")
    visibility_page = VisibilityPage(page)
    visibility_page.open()

    # Проверить, что кнопка изначально видима
    check_method = getattr(visibility_page, button_check_method)
    with allure.step(f"Проверить, что {button_name} видима изначально"):
        assert check_method(), f"{button_name} должна быть видима изначально"

    # Скрыть кнопки
    visibility_page.click_hide_button()

    # После скрытия: либо невидима, либо (если предусмотрено) имеет белый фон
    with allure.step(f"Проверить, что {button_name} скрыта после нажатия Hide"):
        if alt_after_hide_method:
            alt_method = getattr(visibility_page, alt_after_hide_method)
            assert (not check_method()) or alt_method(), f"{button_name} должна быть невидимой или соответствовать альтернативному критерию визуального скрытия"
        else:
            assert not check_method(), f"{button_name} не должна быть видима после скрытия"
    
    logger.info(f"Тест для {button_name} успешно завершен")
