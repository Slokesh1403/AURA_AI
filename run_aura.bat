
@echo off

title Aura AI - Intelligent AI Assistant

cd /d "%~dp0"

if not exist "venv\Scripts\activate.bat" (
    echo Virtual environment not found.
    echo Please create your Python virtual environment first.
    pause
    exit /b 1
)

call venv\Scripts\activate.bat

echo Starting Aura AI...

python -m streamlit run dashboard/app.py

pause
