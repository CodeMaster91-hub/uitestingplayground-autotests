"""Pytest конфигурация и фикстуры."""

import pytest
from playwright.sync_api import Browser, Page, Playwright, sync_playwright
from config.settings import BROWSER, HEADLESS


@pytest.fixture(scope="session")
def playwright_instance() -> Playwright:
    """Создание экземпляра Playwright для сессии.

    Yields:
        Экземпляр Playwright
    """
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Browser:
    """Создание экземпляра браузера для сессии.

    Args:
        playwright_instance: Экземпляр Playwright

    Yields:
        Экземпляр браузера
    """
    if BROWSER == "chromium":
        browser = playwright_instance.chromium.launch(headless=HEADLESS)
    elif BROWSER == "firefox":
        browser = playwright_instance.firefox.launch(headless=HEADLESS)
    elif BROWSER == "webkit":
        browser = playwright_instance.webkit.launch(headless=HEADLESS)
    else:
        browser = playwright_instance.chromium.launch(headless=HEADLESS)

    yield browser
    browser.close()


@pytest.fixture(scope="function")
def page(browser: Browser) -> Page:
    """Создание новой страницы для каждого теста.

    Args:
        browser: Экземпляр браузера

    Yields:
        Экземпляр страницы
    """
    context = browser.new_context()
    page = context.new_page()
    yield page
    page.close()
    context.close()


@pytest.fixture(scope="session")
def base_url() -> str:
    """Предоставление базового URL для тестов.

    Returns:
        Базовый URL
    """
    from config.settings import BASE_URL
    return BASE_URL
