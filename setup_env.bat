@echo off
cd /d "%~dp0"
chcp 65001 >nul
if not exist .venv (
    echo [INFO] Создание виртуального окружения .venv...
    python -m venv .venv
)

echo [INFO] Установка зависимостей...
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements.txt

echo.
echo [INFO] Установка браузера Playwright...
.venv\Scripts\python -m playwright install chromium

echo.
echo [INFO] Подготовка окружения завершена.
pause
