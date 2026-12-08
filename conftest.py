"""Общие фикстуры.

Браузер, контекст и страницу (`page`) даёт плагин pytest-playwright,
адрес сайта — `base_url` из pytest.ini (переопределяется `--base-url`).
"""

import allure
import pytest
from playwright.sync_api import Page, expect

TIMEOUT_MS = 10_000

expect.set_options(timeout=TIMEOUT_MS)


@pytest.fixture(autouse=True)
def _default_timeout(page: Page) -> None:
    page.set_default_timeout(TIMEOUT_MS)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    """При падении теста прикладывает к Allure-отчёту снимок страницы."""
    outcome = yield
    report = outcome.get_result()
    page = item.funcargs.get("page") if hasattr(item, "funcargs") else None
    if report.when == "call" and report.failed and page is not None:
        try:
            screenshot = page.screenshot(full_page=True)
        except Exception:  # страница или браузер уже закрыты — снимок не нужен для прогона
            return
        allure.attach(screenshot, name="Снимок при падении", attachment_type=allure.attachment_type.PNG)
