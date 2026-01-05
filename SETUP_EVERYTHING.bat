@echo off
title SafwaanBuddy - Complete Automated Setup
color 0B
mode con: cols=100 lines=40

REM ============================================================================
REM SafwaanBuddy - Complete Automated Installation & Setup
REM This script will install and configure everything automatically
REM ============================================================================

echo.
echo ================================================================================
echo.
echo     ███████╗ █████╗ ███████╗██╗    ██╗ █████╗  █████╗ ███╗   ██╗
echo     ██╔════╝██╔══██╗██╔════╝██║    ██║██╔══██╗██╔══██╗████╗  ██║
echo     ███████╗███████║█████╗  ██║ █╗ ██║███████║███████║██╔██╗ ██║
echo     ╚════██║██╔══██║██╔══╝  ██║███╗██║██╔══██║██╔══██║██║╚██╗██║
echo     ███████║██║  ██║██║     ╚███╔███╔╝██║  ██║██║  ██║██║ ╚████║
echo     ╚══════╝╚═╝  ╚═╝╚═╝      ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝
echo.
echo                    COMPLETE AUTOMATED SETUP
echo.
echo ================================================================================
echo.
echo This will automatically:
echo   [1] Check Python installation
echo   [2] Install all dependencies
echo   [3] Configure API keys
echo   [4] Verify setup
echo   [5] Launch SafwaanBuddy
echo.
echo Press any key to start...
pause >nul

REM ============================================================================
REM STEP 1: Check Python Installation
REM ============================================================================

echo.
echo ================================================================================
echo STEP 1/5: Checking Python Installation
echo ================================================================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [X] ERROR: Python is not installed!
    echo.
    echo Please install Python 3.11 or higher from:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANT: Check "Add Python to PATH" during installation!
    echo.
    echo After installing Python, restart your computer and run this script again.
    echo.
    pause
    exit /b 1
)

echo [OK] Python is installed!
python --version
echo.

REM Check Python version
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Python version: %PYTHON_VERSION%
echo.

REM ============================================================================
REM STEP 2: Upgrade pip
REM ============================================================================

echo ================================================================================
echo STEP 2/5: Upgrading pip
echo ================================================================================
echo.

python -m pip install --upgrade pip --quiet
if errorlevel 1 (
    echo [!] Warning: Could not upgrade pip, continuing anyway...
) else (
    echo [OK] pip upgraded successfully!
)
echo.

REM ============================================================================
REM STEP 3: Install Dependencies
REM ============================================================================

echo ================================================================================
echo STEP 3/5: Installing Dependencies
echo ================================================================================
echo.
echo This may take 5-10 minutes. Please wait...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [!] WARNING: Some packages may have failed to install.
    echo.
    echo Common issues:
    echo   - PyAudio: Try "pip install pipwin" then "pipwin install pyaudio"
    echo   - PyQt6: Try "pip install PyQt6 --upgrade"
    echo.
    echo You can continue, but some features may not work.
    echo.
    choice /C YN /M "Continue anyway"
    if errorlevel 2 exit /b 1
) else (
    echo.
    echo [OK] All dependencies installed successfully!
)
echo.

REM ============================================================================
REM STEP 4: Configure API Key
REM ============================================================================

echo ================================================================================
echo STEP 4/5: Configuring API Key
echo ================================================================================
echo.

REM Check if .env exists
if exist .env (
    echo [OK] .env file already exists
    echo.
    
    REM Check if API key is configured
    findstr /C:"GEMINI_API_KEY=your_gemini_api_key_here" .env >nul
    if errorlevel 1 (
        echo [OK] API key appears to be configured
        echo.
    ) else (
        echo [!] API key not configured yet
        goto :configure_api_key
    )
) else (
    echo [!] .env file not found, creating from template...
    copy .env.template .env >nul
    echo [OK] .env file created
    echo.
    goto :configure_api_key
)

goto :skip_api_config

:configure_api_key
echo.
echo ================================================================================
echo                          API KEY CONFIGURATION
echo ================================================================================
echo.
echo SafwaanBuddy needs a FREE Google Gemini API key to work.
echo.
echo To get your FREE API key:
echo   1. Visit: https://makersuite.google.com/app/apikey
echo   2. Sign in with your Google account
echo   3. Click "Create API Key"
echo   4. Copy the key
echo.
echo Opening browser to get API key...
timeout /t 2 >nul
start https://makersuite.google.com/app/apikey
echo.
echo.
set /p API_KEY="Paste your Gemini API key here: "

if "%API_KEY%"=="" (
    echo.
    echo [!] No API key entered. You can configure it later by editing .env file.
    echo.
) else (
    REM Update .env file with API key
    powershell -Command "(Get-Content .env) -replace 'GEMINI_API_KEY=your_gemini_api_key_here', 'GEMINI_API_KEY=%API_KEY%' | Set-Content .env"
    echo.
    echo [OK] API key configured successfully!
    echo.
)

:skip_api_config

REM ============================================================================
REM STEP 5: Verify Setup
REM ============================================================================

echo ================================================================================
echo STEP 5/5: Verifying Setup
echo ================================================================================
echo.

python verify_setup.py

if errorlevel 1 (
    echo.
    echo [!] Setup verification found some issues.
    echo.
    echo You can still try to run SafwaanBuddy, but some features may not work.
    echo.
    choice /C YN /M "Continue anyway"
    if errorlevel 2 exit /b 1
)

REM ============================================================================
REM SETUP COMPLETE - Edition Selection
REM ============================================================================

echo.
echo ================================================================================
echo                          SETUP COMPLETE!
echo ================================================================================
echo.
echo SafwaanBuddy is now ready to use!
echo.
echo Choose your edition:
echo.
echo   [1] Standard Edition      - Basic features, good for beginners
echo   [2] ULTIMATE Edition      - Advanced features, realistic voice
echo   [3] PRO MAX Edition       - Maximum features, vision AI
echo   [4] MASTER Edition        - Enterprise-grade, premium UI
echo   [5] Exit
echo.
set /p EDITION="Enter your choice (1-5): "

if "%EDITION%"=="1" (
    echo.
    echo Launching Standard Edition...
    echo.
    timeout /t 2 >nul
    python main.py
) else if "%EDITION%"=="2" (
    echo.
    echo Launching ULTIMATE Edition...
    echo.
    timeout /t 2 >nul
    python safwaan_ultimate.py
) else if "%EDITION%"=="3" (
    echo.
    echo Launching PRO MAX Edition...
    echo.
    timeout /t 2 >nul
    python safwaan_pro_max.py
) else if "%EDITION%"=="4" (
    echo.
    echo Launching MASTER Edition...
    echo.
    timeout /t 2 >nul
    python safwaan_master.py
) else (
    echo.
    echo Exiting...
    timeout /t 1 >nul
    exit /b 0
)

echo.
echo ================================================================================
echo.
pause