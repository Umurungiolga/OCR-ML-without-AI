@echo off
echo Starting OCR Scanner Application...
python ocr_scanner.py
if errorlevel 1 (
    echo.
    echo ERROR: Failed to start application!
    echo Make sure you have:
    echo 1. Installed all dependencies (run setup.bat first)
    echo 2. Installed Tesseract OCR
    echo.
    pause
)
