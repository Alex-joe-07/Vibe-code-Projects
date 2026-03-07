#!/bin/bash

# EV Battery Health & Life Prediction System - Launch Script (macOS/Linux)

echo "============================================================"
echo "  EV BATTERY HEALTH & LIFE PREDICTION SYSTEM"
echo "  Quick Launch Script"
echo "============================================================"
echo ""

# Detect Python version
python_cmd=""
for cmd in python3 python; do
    if command -v $cmd &> /dev/null; then
        version=$($cmd --version 2>&1 | awk '{print $2}')
        major=$(echo $version | cut -d. -f1)
        minor=$(echo $version | cut -d. -f2)
        
        if [ "$major" -eq 3 ] && [ "$minor" -ge 10 ]; then
            python_cmd=$cmd
            echo "✓ Found Python $version"
            break
        fi
    fi
done

if [ -z "$python_cmd" ]; then
    echo "✗ ERROR: Python 3.10+ not found"
    echo "Please install Python 3.10 or later"
    exit 1
fi

# Check if model exists
echo "[1/3] Checking if model exists..."
if [ ! -f "battery_model.pkl" ]; then
    echo "[2/3] Training model... This may take a minute."
    $python_cmd train.py
    if [ $? -ne 0 ]; then
        echo "✗ ERROR: Model training failed"
        exit 1
    fi
else
    echo "[2/3] Model already trained. Skipping training step."
fi

# Launch Streamlit
echo "[3/3] Launching Streamlit application..."
echo ""
echo "Application will open at http://localhost:8501"
echo "Press Ctrl+C to stop the server"
echo ""

$python_cmd -m streamlit run app.py --logger.level=warning
