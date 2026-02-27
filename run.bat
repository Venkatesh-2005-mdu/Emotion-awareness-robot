@echo off
REM Emotion Awareness Bot - Windows Server Run Script

if not exist venv (
    echo ERROR: Virtual environment not found!
    echo Please run setup.bat first
    pause
    exit /b 1
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo ===============================================
echo Starting Emotion Awareness Bot
echo ===============================================
echo.
echo Flask server starting...
echo Open your browser to: http://localhost:5000
echo.
echo Press CTRL+C to stop the server
echo.

cd backend
python app.py

pause
