@echo off
echo [INFO] Проверка и установка зависимостей...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo.
echo [INFO] Проверка и установка браузеров Playwright...
python -m playwright install --with-deps chromium

echo.
echo [INFO] Подготовка окружения завершена.
pause
