@echo off
title SafwaanBuddy HYPER ULTIMATE - Complete Installer
color 0A
setlocal enabledelayedexpansion

echo.
echo ========================================================================
echo.
echo     SAFWAANBUDDY HYPER ULTIMATE - COMPLETE INSTALLER
echo     Version 3.0 - Windows 11 Optimized
echo.
echo ========================================================================
echo.

REM ============================================================================
REM STEP 1: Check Python
REM ============================================================================
echo [1/6] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo.
    echo Please install Python 3.11 from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation!
    pause
    exit /b 1
)

python --version
echo [OK] Python found!
echo.

REM ============================================================================
REM STEP 2: Upgrade pip
REM ============================================================================
echo [2/6] Upgrading pip...
python -m pip install --upgrade pip --quiet
if errorlevel 1 (
    echo [WARNING] Could not upgrade pip, continuing anyway...
) else (
    echo [OK] pip upgraded!
)
echo.

REM ============================================================================
REM STEP 3: CRITICAL - Uninstall conflicting packages
REM ============================================================================
echo [3/6] Removing conflicting packages...
echo This fixes NumPy/OpenCV compatibility issues...
python -m pip uninstall -y numpy opencv-python opencv-contrib-python pyautogui pyscreeze >nul 2>&1
echo [OK] Conflicting packages removed!
echo.

REM ============================================================================
REM STEP 4: Install NumPy 1.24.3 FIRST (CRITICAL!)
REM ============================================================================
echo [4/6] Installing NumPy 1.24.3 (CRITICAL for Windows 11)...
python -m pip install "numpy==1.24.3" --no-cache-dir
if errorlevel 1 (
    echo [ERROR] Failed to install NumPy 1.24.3!
    pause
    exit /b 1
)
echo [OK] NumPy 1.24.3 installed!
echo.

REM ============================================================================
REM STEP 5: Install ALL dependencies with exact versions
REM ============================================================================
echo [5/6] Installing all dependencies...
echo This may take 5-10 minutes...
echo.

python -m pip install --no-cache-dir ^
    "opencv-python==4.8.1.78" ^
    "opencv-contrib-python==4.8.1.78" ^
    "PyQt6==6.6.1" ^
    "PyQt6-Qt6==6.6.1" ^
    "PyQt6-sip==13.6.0" ^
    "SpeechRecognition==3.10.0" ^
    "pyaudio==0.2.14" ^
    "edge-tts==6.1.9" ^
    "pygame==2.5.2" ^
    "pyautogui==0.9.54" ^
    "pyscreeze==0.1.30" ^
    "psutil==5.9.6" ^
    "requests==2.31.0" ^
    "beautifulsoup4==4.12.2" ^
    "Pillow==10.1.0" ^
    "pytesseract==0.3.10" ^
    "pynput==1.7.6" ^
    "pywin32==306" ^
    "schedule==1.2.0" ^
    "keyboard==0.13.5" ^
    "mouse==0.7.1" ^
    "google-generativeai==0.3.2"

if errorlevel 1 (
    echo.
    echo [ERROR] Some packages failed to install!
    echo.
    echo Common fixes:
    echo 1. Install Visual C++ Redistributable from Microsoft
    echo 2. Install PyAudio from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
    echo 3. Run this script as Administrator
    echo.
    pause
    exit /b 1
)

echo.
echo [OK] All dependencies installed!
echo.

REM ============================================================================
REM STEP 6: Verify installation
REM ============================================================================
echo [6/6] Verifying installation...
python -c "import numpy; print('NumPy:', numpy.__version__)" 2>nul
if errorlevel 1 (
    echo [ERROR] NumPy verification failed!
    pause
    exit /b 1
)

python -c "import cv2; print('OpenCV:', cv2.__version__)" 2>nul
if errorlevel 1 (
    echo [ERROR] OpenCV verification failed!
    pause
    exit /b 1
)

python -c "import PyQt6; print('PyQt6: OK')" 2>nul
if errorlevel 1 (
    echo [ERROR] PyQt6 verification failed!
    pause
    exit /b 1
)

echo [OK] All packages verified!
echo.

REM ============================================================================
REM SUCCESS - Launch SafwaanBuddy
REM ============================================================================
echo ========================================================================
echo.
echo     INSTALLATION COMPLETE!
echo     All dependencies installed successfully!
echo.
echo ========================================================================
echo.
echo Starting SafwaanBuddy HYPER ULTIMATE...
echo.

REM Try to run the main application
if exist "main.py" (
    python main.py
) else if exist "safwaan_complete.py" (
    python safwaan_complete.py
) else if exist "safwaan_ultimate.py" (
    python safwaan_ultimate.py
) else (
    echo [ERROR] No main application file found!
    echo Please make sure you're in the SafwaanBuddy directory.
    pause
    exit /b 1
)

REM If we get here, the application closed
echo.
echo SafwaanBuddy closed.
pause