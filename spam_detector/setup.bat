@echo off
REM =======================================================
REM Spam Email Detection System - Windows Setup Script
REM =======================================================

echo.
echo ======================================================
echo Spam Email Detection System - Automated Setup
echo ======================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Python found. Proceeding...
python --version
echo.

REM Check if spam.csv exists in parent directory
if not exist "..\spam.csv" (
    echo Error: spam.csv not found in parent directory!
    echo Please ensure spam.csv is located at: ..\spam.csv
    pause
    exit /b 1
)

echo [2/5] Dataset found. Proceeding...
echo.

REM Create virtual environment
if not exist "venv" (
    echo [3/5] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error creating virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
) else (
    echo [3/5] Virtual environment already exists. Skipping...
)
echo.

REM Activate virtual environment
echo [4/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo Error activating virtual environment
    pause
    exit /b 1
)
echo Virtual environment activated!
echo.

REM Install requirements
echo [5/5] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully!
echo.

echo ======================================================
echo Setup completed successfully!
echo ======================================================
echo.
echo Next steps:
echo 1. Run training script: python train_model.py
echo 2. Start Flask app: python app/app.py
echo 3. Open browser: http://localhost:5000
echo.
echo Virtual environment is still active.
echo Press any key to continue...
pause
