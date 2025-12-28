@echo off
REM Compliance Auditor Startup Script for Windows

echo ========================================
echo   COMPLIANCE AUDITOR SETUP
echo ========================================

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and add it to your PATH
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing requirements...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install requirements
    pause
    exit /b 1
)

echo.
echo ========================================
echo   SETUP COMPLETE!
echo ========================================
echo.
echo Available commands:
echo   python cli.py --framework SOC2 --sample --pretty
echo   python api.py
echo   python demo.py
echo.
echo API will be available at: http://localhost:8000
echo API docs at: http://localhost:8000/docs
echo.

REM Keep window open
pause