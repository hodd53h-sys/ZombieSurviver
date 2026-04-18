#!/bin/bash

echo "🔍 Проверка Python..."

# проверка python3
if command -v python3 &> /dev/null
then
    PYTHON=python3
elif command -v python &> /dev/null
then
    PYTHON=python
else
    echo "❌ Python не найден. Устанавливаем..."

    # определение ОС
    if [ -f /etc/debian_version ]; then
        sudo apt update
        sudo apt install -y python3 python3-pip
        PYTHON=python3

    elif [ -f /etc/arch-release ]; then
        sudo pacman -Sy python python-pip
        PYTHON=python

    elif [ -f /etc/redhat-release ]; then
        sudo dnf install -y python3 python3-pip
        PYTHON=python3

    else
        echo "⚠️ Неизвестная ОС. Установи Python вручную."
        exit 1
    fi
fi

echo "✅ Используем: $PYTHON"

# проверка pip
echo "🔍 Проверка pip..."
$PYTHON -m ensurepip --upgrade

# установка библиотек
echo "📦 Установка numpy и pygame..."
$PYTHON -m pip install numpy pygame --break-system-packages

echo "🎉 Готово!"
