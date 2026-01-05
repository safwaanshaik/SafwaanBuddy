@echo off
title SafwaanBuddy HYPER ULTIMATE - Windows 11 Launcher
color 0A
setlocal enabledelayedexpansion

echo.
echo ========================================================================
echo.
echo     SAFWAANBUDDY HYPER ULTIMATE - AI VOICE ASSISTANT
echo     Version 3.0 HYPER ULTIMATE
echo     Windows 11 Optimized
echo.
echo ========================================================================
echo.

REM ============================================================================
REM STEP 1: Check Python Installation
REM ============================================================================
echo [STEP 1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.11 or higher.
    echo Download from: https://www.python.org/downloads/
    echo.
    echo IMPORTANT: Check "Add Python to PATH" during installation!
    pause
    exit /b 1
)

python --version
echo [OK] Python found!
echo.

REM ============================================================================
REM STEP 2: Upgrade pip
REM ============================================================================
echo [STEP 2/5] Upgrading pip to latest version...
python -m pip install --upgrade pip --quiet
if errorlevel 1 (
    echo [WARNING] Could not upgrade pip, continuing with current version...
) else (
    echo [OK] pip upgraded successfully!
)
echo.

REM ============================================================================
REM STEP 3: Install Dependencies
REM ============================================================================
echo [STEP 3/5] Installing dependencies...
echo This may take 5-10 minutes on first run...
echo.

REM Install from requirements file (sqlite3 is built-in, so it will be skipped)
python -m pip install -r requirements_production.txt --quiet
if errorlevel 1 (
    echo [WARNING] Some packages may have failed to install.
    echo Trying individual installation...
    
    REM Install critical packages one by one
    echo Installing PyQt6...
    python -m pip install PyQt6 --quiet
    
    echo Installing speech recognition...
    python -m pip install SpeechRecognition --quiet
    
    echo Installing edge-tts...
    python -m pip install edge-tts --quiet
    
    echo Installing pygame...
    python -m pip install pygame --quiet
    
    echo Installing other dependencies...
    python -m pip install numpy scipy pillow requests beautifulsoup4 flask psutil pyautogui --quiet
)

echo [OK] Dependencies installed!
echo.

REM ============================================================================
REM STEP 4: Setup Environment
REM ============================================================================
echo [STEP 4/5] Setting up environment...

REM Create necessary directories
if not exist "data" mkdir data
if not exist "logs" mkdir logs
if not exist "cache" mkdir cache
if not exist "plugins" mkdir plugins
if not exist "screenshots" mkdir screenshots

REM Copy .env template if .env doesn't exist
if not exist ".env" (
    if exist ".env.template" (
        copy ".env.template" ".env" >nul
        echo [OK] Created .env file from template
    )
)

echo [OK] Environment setup complete!
echo.

REM ============================================================================
REM STEP 5: Launch Application
REM ============================================================================
echo [STEP 5/5] Launching SafwaanBuddy HYPER ULTIMATE...
echo.
echo ========================================================================
echo     STARTING AI VOICE ASSISTANT
echo ========================================================================
echo.
echo Say "Safwaan" or "Hey Safwaan" to activate!
echo.

REM Launch the application
python safwaan_hyper_ultimate.py

REM If application exits with error
if errorlevel 1 (
    echo.
    echo ========================================================================
    echo [ERROR] Application exited with an error
    echo ========================================================================
    echo.
    echo Troubleshooting:
    echo 1. Check logs in safwaan_hyper_ultimate.log
    echo 2. Verify all dependencies installed correctly
    echo 3. Make sure microphone is connected
    echo 4. Try running: python TEST_ALL_IMPORTS.py
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================================================
echo     SafwaanBuddy HYPER ULTIMATE Closed
echo ========================================================================
echo.
pause