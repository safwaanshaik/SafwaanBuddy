@echo off
echo ========================================
echo   SafwaanBuddy Installation Script
echo ========================================
echo.
echo This will install all required dependencies.
echo Please wait...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.11 or higher from python.org
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python found!
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install requirements
echo Installing dependencies...
echo This may take 5-10 minutes...
echo.
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo WARNING: Some packages may have failed to install.
    echo.
    echo If PyAudio failed, try:
    echo   pip install pipwin
    echo   pipwin install pyaudio
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Copy .env.template to .env
echo 2. Add your Gemini API key to .env
echo 3. Run: python main.py
echo.
echo See SETUP_GUIDE.md for detailed instructions.
echo.
pause