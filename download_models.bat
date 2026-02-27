@echo off
REM Model Downloader Script

cd backend
python -c "import whisper; print('Downloading Whisper base model...'); whisper.load_model('base'); print('✓ Whisper model downloaded')"
python -c "import tensorflow as tf; print('TensorFlow version:', tf.__version__)"

cd ..
echo.
echo ✓ Models downloaded successfully
pause
