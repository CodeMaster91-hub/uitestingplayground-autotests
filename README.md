# UI-автотесты для UI Testing Playground

[![UI tests](https://github.com/CodeMaster91-hub/uitestingplayground-autotests/actions/workflows/tests.yml/badge.svg)](https://github.com/CodeMaster91-hub/uitestingplayground-autotests/actions/workflows/tests.yml)
[![Allure Report](https://img.shields.io/badge/Allure-отчёт-orange)](https://codemaster91-hub.github.io/uitestingplayground-autotests/)

Учебный проект автоматизации UI-тестирования на Python: сценарии для
[UI Testing Playground](http://uitestingplayground.com) — сайта с типичными
ловушками для автотестов.

**Стек:** Python 3.10+, Playwright, pytest, pytest-playwright, Allure, GitHub Actions.

## Что проверяется

| Страница | Сценарии |
|---|---|
| [Alerts](http://uitestingplayground.com/alerts) | перехват JavaScript-алерта и проверка его текста |
| [Text Input](http://uitestingplayground.com/textinput) | кнопка получает введённое имя (в том числе спецсимволы); пустой ввод не меняет кнопку |
| [Visibility](http://uitestingplayground.com/visibility) | семь способов спрятать элемент: удаление из DOM, нулевая ширина, перекрытие, `opacity: 0`, `visibility: hidden`, `display: none`, вынос за экран |

Самое интересное — Visibility. `to_be_hidden()` в Playwright подходит не для
всех случаев: элемент с `opacity: 0`, перекрытый другим элементом или
вынесенный за экран Playwright считает видимым. Поэтому для каждой кнопки
проверяется именно тот способ, которым её спрятали: CSS-свойство,
`not_to_be_in_viewport()` или `document.elementFromPoint` для перекрытия.

## Устройство

```
pages/        Page Objects: локаторы и действия, без проверок
tests/        тесты: проверки через expect с авто-ожиданием
conftest.py   общий таймаут и снимок страницы в Allure при падении
pytest.ini    base_url, Allure, маркеры
```

Браузер, контекст и страницу даёт плагин pytest-playwright: каждый тест
получает чистый контекст браузера.

## Запуск

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium

pytest                        # все тесты, браузер без окна
pytest -m smoke               # только быстрые проверки
pytest --headed --slowmo 500  # с окном браузера, замедленно
pytest --browser firefox      # другой браузер (нужен playwright install firefox)
```

На Windows то же делают `setup_env.bat` (создаёт `.venv` и ставит всё в неё) и
`run_tests.bat` (запускает pytest из `.venv`, аргументы передаёт дальше).

## Отчёт Allure

Результаты пишутся в `allure-results/`. Посмотреть отчёт локально (нужен
[Allure CLI](https://allurereport.org/docs/install/)):

```bash
allure serve allure-results
```

или `view_report.bat`. Отчёт последнего прогона на `main`:
**https://codemaster91-hub.github.io/uitestingplayground-autotests/**

В CI отчёт собирается на каждый прогон и лежит в
артефактах сборки; для ветки `main` он публикуется на GitHub Pages (в настройках
репозитория: Settings → Pages → Source: GitHub Actions). К упавшему тесту
прикладывается снимок страницы.
