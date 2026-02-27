@echo off
REM Emotion Awareness Bot - Windows Setup & Run Script

cls
echo ===============================================
echo Emotion Awareness Bot - Windows Setup
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo Python found:
python --version
echo.

REM Check if virtual environment exists
if exist venv (
    echo ✓ Virtual environment already exists
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo ✓ Virtual environment created and activated
)

echo ✓ Virtual environment active
echo.

REM Run setup.py
echo Running setup script...
echo This may take several minutes...
python setup.py

if errorlevel 1 (
    echo ERROR: Setup failed
    pause
    exit /b 1
)

echo.
echo ===============================================
echo Setup Complete!
echo ===============================================
echo.
echo Next steps:
echo 1. Edit .env file with your OpenAI API key:
echo    notepad .env
echo.
echo 2. Run the server:
echo    python run.py
echo.
echo 3. Open browser to: http://localhost:5000
echo.
pause
