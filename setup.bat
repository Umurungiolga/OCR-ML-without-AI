@echo off
echo ========================================
echo OCR Scanner - Setup Script
echo ========================================
echo.

echo Step 1: Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo.
echo Step 2: Installing Python dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Failed to install dependencies!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo IMPORTANT: Make sure Tesseract OCR is installed!
echo Download from: https://github.com/UB-Mannheim/tesseract/wiki
echo.
echo To run the application, use: python ocr_scanner.py
echo.
pause

