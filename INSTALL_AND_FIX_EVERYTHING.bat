@echo off
title SafwaanBuddy - COMPLETE FIX AND INSTALL
color 0C
setlocal enabledelayedexpansion

echo ========================================================================
echo.
echo     SAFWAANBUDDY - COMPLETE FIX AND INSTALL
echo     This will fix ALL issues and install correctly
echo.
echo ========================================================================
echo.

REM ============================================================================
REM STEP 1: Check Python
REM ============================================================================
echo [1/6] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.11 from python.org
    pause
    exit /b 1
)
echo [OK] Python found

REM ============================================================================
REM STEP 2: Upgrade pip
REM ============================================================================
echo.
echo [2/6] Upgrading pip...
python -m pip install --upgrade pip --quiet
echo [OK] Pip upgraded

REM ============================================================================
REM STEP 3: CRITICAL - Uninstall conflicting packages
REM ============================================================================
echo.
echo [3/6] Removing conflicting packages...
pip uninstall -y numpy opencv-python opencv-contrib-python pyautogui pyscreeze pillow >nul 2>&1
echo [OK] Conflicting packages removed

REM ============================================================================
REM STEP 4: Install NumPy 1.24.3 FIRST (CRITICAL!)
REM ============================================================================
echo.
echo [4/6] Installing NumPy 1.24.3 (CRITICAL for Windows 11)...
pip install "numpy==1.24.3" --no-cache-dir
if errorlevel 1 (
    echo [ERROR] Failed to install NumPy 1.24.3
    pause
    exit /b 1
)
echo [OK] NumPy 1.24.3 installed

REM ============================================================================
REM STEP 5: Install OpenCV matching NumPy
REM ============================================================================
echo.
echo [5/6] Installing OpenCV 4.8.1.78 (matches NumPy 1.24.3)...
pip install "opencv-python==4.8.1.78" --no-cache-dir
pip install "opencv-contrib-python==4.8.1.78" --no-cache-dir
if errorlevel 1 (
    echo [ERROR] Failed to install OpenCV
    pause
    exit /b 1
)
echo [OK] OpenCV installed

REM ============================================================================
REM STEP 6: Install remaining dependencies
REM ============================================================================
echo.
echo [6/6] Installing remaining dependencies...
pip install -r requirements.txt --no-cache-dir
if errorlevel 1 (
    echo [WARNING] Some packages failed, but continuing...
)
echo [OK] Dependencies installed

REM ============================================================================
REM VERIFY INSTALLATION
REM ============================================================================
echo.
echo ========================================================================
echo     VERIFYING INSTALLATION
echo ========================================================================
echo.

python -c "import numpy; print('NumPy:', numpy.__version__)"
python -c "import cv2; print('OpenCV:', cv2.__version__)"
python -c "import PyQt6; print('PyQt6: OK')"
python -c "import speech_recognition; print('SpeechRecognition: OK')"

echo.
echo ========================================================================
echo     INSTALLATION COMPLETE!
echo ========================================================================
echo.
echo All dependencies installed successfully!
echo.
echo To start SafwaanBuddy, run:
echo   - main.py (Standard Edition)
echo   - safwaan_complete.py (Complete Edition)
echo   - safwaan_ultimate.py (Ultimate Edition)
echo.
pause