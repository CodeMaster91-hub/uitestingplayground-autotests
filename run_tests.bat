@echo off
echo [INFO] Запуск тестов и сбор результатов Allure...
python -m pytest tests/ -v -s --tb=short --alluredir=allure-results

echo.
echo [INFO] Тесты завершены. Для просмотра отчета запустите view_report.bat
pause
