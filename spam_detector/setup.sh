#!/bin/bash

# =======================================================
# Spam Email Detection System - Unix Setup Script
# =======================================================

echo ""
echo "======================================================"
echo "Spam Email Detection System - Automated Setup"
echo "======================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ using:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "  macOS: brew install python3"
    exit 1
fi

echo "[1/5] Python found. Proceeding..."
python3 --version
echo ""

# Check if spam.csv exists
if [ ! -f "../spam.csv" ]; then
    echo "Error: spam.csv not found in parent directory!"
    echo "Please ensure spam.csv is located at: ../spam.csv"
    exit 1
fi

echo "[2/5] Dataset found. Proceeding..."
echo ""

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "[3/5] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Error creating virtual environment"
        exit 1
    fi
    echo "Virtual environment created successfully!"
else
    echo "[3/5] Virtual environment already exists. Skipping..."
fi
echo ""

# Activate virtual environment
echo "[4/5] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "Error activating virtual environment"
    exit 1
fi
echo "Virtual environment activated!"
echo ""

# Install requirements
echo "[5/5] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error installing dependencies"
    exit 1
fi
echo "Dependencies installed successfully!"
echo ""

echo "======================================================"
echo "Setup completed successfully!"
echo "======================================================"
echo ""
echo "Next steps:"
echo "1. Run training script: python train_model.py"
echo "2. Start Flask app: python app/app.py"
echo "3. Open browser: http://localhost:5000"
echo ""
echo "Virtual environment is still active."
echo ""
