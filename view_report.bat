@echo off
cd /d "%~dp0"
chcp 65001 >nul
set ALLURE_RESULTS=allure-results
set ALLURE_REPORT=allure-report

echo [INFO] Проверка наличия Allure CLI...
allure --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Allure CLI не найден в PATH!
    echo [INFO] Пожалуйста, установите Allure:
    echo [INFO] 1. Скачайте: https://github.com/allure-framework/allure2/releases
    echo [INFO] 2. Распакуйте и добавьте папку 'bin' в системный PATH.
    echo [INFO] Или используйте Scoop: 'scoop install allure'
    pause
    exit /b 1
)

if not exist %ALLURE_RESULTS% (
    echo [ERROR] Папка %ALLURE_RESULTS% не найдена. Сначала запустите тесты.
    pause
    exit /b 1
)

echo [INFO] Генерация и запуск отчета...
allure serve %ALLURE_RESULTS%
