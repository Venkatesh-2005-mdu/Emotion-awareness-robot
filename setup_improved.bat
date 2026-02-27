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

REM Upgrade pip first
echo Upgrading pip...
python -m pip install --upgrade pip setuptools wheel
if errorlevel 1 (
    echo WARNING: pip upgrade had issues, continuing anyway...
)

echo.
echo Installing dependencies from requirements.txt...
echo This may take 5-10 minutes on first run...
echo.

REM Install with retry logic
python -m pip install -r requirements.txt --timeout=60 --retries 5

if errorlevel 1 (
    echo.
    echo WARNING: Some packages failed to install
    echo Retrying with --no-cache-dir...
    python -m pip install -r requirements.txt --no-cache-dir --timeout=60 --retries 5
    
    if errorlevel 1 (
        echo.
        echo ERROR: Installation failed even with retries
        echo.
        echo This could be due to:
        echo 1. Network issues
        echo 2. Missing build tools (Visual C++)
        echo 3. Package compatibility issues
        echo.
        echo Try:
        echo - Check your internet connection
        echo - Close other applications
        echo - Run setup.bat again
        echo.
        pause
        exit /b 1
    )
)

echo.
echo Installing Whisper model (this may take 2-3 minutes)...
python -c "import whisper; whisper.load_model('base')" 2>nul
if errorlevel 1 (
    echo NOTE: Whisper model will download on first use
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
echo    run.bat
echo.
echo 3. Open browser to: http://localhost:5000
echo.
pause
