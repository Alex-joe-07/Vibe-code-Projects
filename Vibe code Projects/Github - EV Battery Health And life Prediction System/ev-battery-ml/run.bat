@echo off
REM EV Battery Health & Life Prediction System - Launch Script

echo ============================================================
echo  EV BATTERY HEALTH & LIFE PREDICTION SYSTEM
echo  Quick Launch Script
echo ============================================================
echo.

REM Check if Python is installed
"C:/Program Files/Python312/python.exe" --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python 3.12 not found at C:/Program Files/Python312/python.exe
    echo Please install Python 3.10 or later
    pause
    exit /b 1
)

echo [1/3] Checking if model exists...
if not exist "battery_model.pkl" (
    echo [2/3] Training model... This may take a minute.
    "C:/Program Files/Python312/python.exe" train.py
    if %errorlevel% neq 0 (
        echo ERROR: Model training failed
        pause
        exit /b 1
    )
) else (
    echo [2/3] Model already trained. Skipping training step.
)

echo [3/3] Launching Streamlit application...
echo.
echo Opening application at http://localhost:8501
echo Press Ctrl+C to stop the server
echo.

"C:/Program Files/Python312/python.exe" -m streamlit run app.py --logger.level=warning

pause
