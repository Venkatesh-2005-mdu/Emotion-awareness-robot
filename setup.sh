#!/bin/bash
# Emotion Awareness Bot - Linux/Mac Setup & Run Script

clear
echo "==============================================="
echo "Emotion Awareness Bot - Setup"
echo "==============================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ using:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip python3-venv"
    echo "  Mac: brew install python3"
    exit 1
fi

echo "Python found:"
python3 --version
echo ""

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "✓ Virtual environment already exists"
    echo "Activating virtual environment..."
    source venv/bin/activate
else
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✓ Virtual environment created and activated"
fi

echo "✓ Virtual environment active"
echo ""

# Run setup.py
echo "Running setup script..."
echo "This may take several minutes..."
python3 setup.py

if [ $? -ne 0 ]; then
    echo "ERROR: Setup failed"
    exit 1
fi

echo ""
echo "==============================================="
echo "Setup Complete!"
echo "==============================================="
echo ""
echo "Next steps:"
echo "1. Copy .env.template to .env:"
echo "   cp .env.template .env"
echo ""
echo "2. Edit .env file with your API key:"
echo "   nano .env"
echo ""
echo "3. Run the server:"
echo "   source venv/bin/activate"
echo "   python3 run.py"
echo ""
echo "4. Open browser to: http://localhost:5000"
echo ""
