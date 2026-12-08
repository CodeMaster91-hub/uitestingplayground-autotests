"""Кнопка Hide прячет кнопки семью разными способами.

`to_be_hidden` в Playwright срабатывает не для всех: элемент с opacity: 0,
перекрытый другим элементом или вынесенный за экран Playwright считает
видимым. Поэтому для каждой кнопки — своя проверка того способа, которым
её спрятали.
"""

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.visibility_page import VisibilityPage


def _removed(page: VisibilityPage) -> None:
    expect(page.button("Removed")).not_to_be_attached()


def _zero_width(page: VisibilityPage) -> None:
    button = page.button("Zero Width")
    expect(button).to_be_hidden()
    expect(button).to_have_css("width", "0px")


def _overlapped(page: VisibilityPage) -> None:
    expect(page.button("Overlapped")).to_be_visible()
    page.wait_until_covered("Overlapped", cover="#hidingLayer")


def _opacity(page: VisibilityPage) -> None:
    expect(page.button("Opacity 0")).to_have_css("opacity", "0")


def _visibility_hidden(page: VisibilityPage) -> None:
    button = page.button("Visibility Hidden")
    expect(button).to_be_hidden()
    expect(button).to_have_css("visibility", "hidden")


def _display_none(page: VisibilityPage) -> None:
    button = page.button("Display None")
    expect(button).to_be_hidden()
    expect(button).to_have_css("display", "none")


def _offscreen(page: VisibilityPage) -> None:
    button = page.button("Offscreen")
    expect(button).to_be_visible()
    expect(button).not_to_be_in_viewport()


HIDDEN_CHECKS = {
    "Removed": _removed,
    "Zero Width": _zero_width,
    "Overlapped": _overlapped,
    "Opacity 0": _opacity,
    "Visibility Hidden": _visibility_hidden,
    "Display None": _display_none,
    "Offscreen": _offscreen,
}


@allure.epic("Веб-интерфейс")
@allure.feature("Видимость")
@allure.title("Кнопка «{name}» пропадает после нажатия Hide")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("name", list(HIDDEN_CHECKS))
def test_button_disappears_after_hide(page: Page, name: str):
    visibility = VisibilityPage(page)
    visibility.open()
    button = visibility.button(name)

    with allure.step(f"Кнопка «{name}» видна и на экране до нажатия Hide"):
        expect(button).to_be_visible()
        expect(button).to_be_in_viewport()

    visibility.click_hide()

    with allure.step(f"Кнопка «{name}» спрятана"):
        HIDDEN_CHECKS[name](visibility)
