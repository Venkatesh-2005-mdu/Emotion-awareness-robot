@echo off
REM Emotion Awareness Bot - Transfer to Raspberry Pi
REM Run this from Windows PowerShell: .\transfer_to_pi.bat

setlocal enabledelayedexpansion

echo.
echo ====================================================
echo  Emotion Awareness Bot - Transfer to Raspberry Pi
echo ====================================================
echo.

REM Get Pi IP address
set /p PI_IP="Enter Raspberry Pi IP Address (e.g., 192.168.1.100): "
set /p PI_USER="Enter Pi username (default: pi): "
if "!PI_USER!"=="" set PI_USER=pi

echo.
echo Connecting to pi@!PI_IP!...
echo.

REM Create project directory on Pi
echo [1/5] Creating project directory on Pi...
ssh %PI_USER%@%PI_IP% "mkdir -p ~/projects/zenith-rovote"

REM Transfer project files (excluding venv and large files)
echo [2/5] Transferring project files...
scp -r ^
    .\backend %PI_USER%@%PI_IP%:~/projects/zenith-rovote/
scp -r ^
    .\frontend %PI_USER%@%PI_IP%:~/projects/zenith-rovote/
scp -r ^
    .\pi_scripts %PI_USER%@%PI_IP%:~/projects/zenith-rovote/
scp ^
    .\requirements.txt %PI_USER%@%PI_IP%:~/projects/zenith-rovote/
scp ^
    .\run.py %PI_USER%@%PI_IP%:~/projects/zenith-rovote/
scp ^
    \.env.example %PI_USER%@%PI_IP%:~/projects/zenith-rovote/

echo [3/5] Files transferred successfully!
echo.
echo [4/5] On Raspberry Pi, run these commands:
echo.
echo   ssh %PI_USER%@%PI_IP%
echo   cd ~/projects/zenith-rovote
echo   bash pi_setup_auto.sh
echo.
echo [5/5] Then edit .env and add your OpenAI API key:
echo.
echo   nano .env
echo.

echo.
echo ====================================================
echo  Transfer Complete!
echo ====================================================
echo.
echo Next: SSH into Pi and run the auto setup script
echo.
pause
