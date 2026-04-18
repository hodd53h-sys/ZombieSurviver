@echo off
echo 🔍 Проверка Python...

where python >nul 2>nul
if %errorlevel%==0 (
    set PYTHON=python
) else (
    where python3 >nul 2>nul
    if %errorlevel%==0 (
        set PYTHON=python3
    ) else (
        echo ❌ Python не найден!
        echo.
        echo 👉 Установи Python вручную:
        echo 1. Перейди: https://www.python.org/downloads/
        echo 2. Скачай Python
        echo 3. ВАЖНО: поставь галочку "Add Python to PATH"
        echo.
        pause
        exit /b
    )
)

echo ✅ Используем: %PYTHON%

echo 🔍 Проверка pip...
%PYTHON% -m ensurepip

echo 📦 Установка numpy и pygame...
%PYTHON% -m pip install numpy pygame

echo 🎉 Готово!
pause
