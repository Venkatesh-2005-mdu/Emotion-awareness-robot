# Start Emotion Awareness Bot
# Activates venv and runs Flask server

Set-Location c:\Zenith_rovote

Write-Host "=================================" -ForegroundColor Cyan
Write-Host "  EMOTION AWARENESS BOT" -ForegroundColor Cyan
Write-Host "=================================" -ForegroundColor Cyan
Write-Host ""

# Activate virtual environment
Write-Host "Setting up environment..." -ForegroundColor Yellow
& c:\Zenith_rovote\venv\Scripts\Activate.ps1

Write-Host ""
Write-Host "Starting Flask server..." -ForegroundColor Green
Write-Host "Open http://localhost:5000 in your browser"
Write-Host ""

# Run Flask app
python run.py
