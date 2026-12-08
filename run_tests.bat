@echo off
cd /d "%~dp0"
chcp 65001 >nul
echo [INFO] Запуск тестов. Параметры передаются в pytest, например: run_tests.bat --headed -m smoke
.venv\Scripts\python -m pytest %*

echo.
echo [INFO] Тесты завершены. Для просмотра отчёта запустите view_report.bat
pause
