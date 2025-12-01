@echo off
REM Healthcare Security System - Run Script for Windows
REM This script sets up and runs the Streamlit dashboard

echo.
echo ===============================================
echo    Healthcare Security System
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo [OK] Python found
echo.

REM Check if pip is installed
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] pip is not installed. Please install pip.
    pause
    exit /b 1
)

echo [OK] pip found
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ===============================================
echo    Starting Healthcare Security Dashboard
echo ===============================================
echo.
echo Dashboard will open automatically in your browser
echo Press Ctrl+C to stop the server
echo.

REM Run Streamlit (using python -m to avoid PATH issues)
python -m streamlit run app.py

pause

