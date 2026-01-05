@echo off
title SafwaanBuddy ULTIMATE FIX - Windows 11
color 0A
setlocal enabledelayedexpansion

cls
echo.
echo ========================================================================
echo.
echo     SAFWAANBUDDY ULTIMATE FIX AND RUN
echo     Fixes ALL issues and runs SafwaanBuddy
echo     Windows 11 Optimized
echo.
echo ========================================================================
echo.

REM ============================================================================
REM STEP 1: Verify Python
REM ============================================================================
echo [STEP 1/7] Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    color 0C
    echo [ERROR] Python not found!
    echo.
    echo Please install Python 3.11+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
echo [OK] Python found
echo.

REM ============================================================================
REM STEP 2: Upgrade pip
REM ============================================================================
echo [STEP 2/7] Upgrading pip...
python -m pip install --upgrade pip --quiet
echo [OK] pip upgraded
echo.

REM ============================================================================
REM STEP 3: CRITICAL FIX - Uninstall conflicting packages
REM ============================================================================
echo [STEP 3/7] Removing conflicting packages...
pip uninstall -y numpy opencv-python opencv-contrib-python pyautogui pyscreeze pillow >nul 2>&1
echo [OK] Conflicting packages removed
echo.

REM ============================================================================
REM STEP 4: Install NumPy 1.24.3 FIRST (CRITICAL!)
REM ============================================================================
echo [STEP 4/7] Installing NumPy 1.24.3 (CRITICAL for Windows 11)...
pip install "numpy==1.24.3" --no-cache-dir
if errorlevel 1 (
    color 0C
    echo [ERROR] Failed to install NumPy 1.24.3
    pause
    exit /b 1
)
echo [OK] NumPy 1.24.3 installed
echo.

REM ============================================================================
REM STEP 5: Install OpenCV with matching version
REM ============================================================================
echo [STEP 5/7] Installing OpenCV 4.8.1.78...
pip install "opencv-python==4.8.1.78" "opencv-contrib-python==4.8.1.78" --no-cache-dir
if errorlevel 1 (
    color 0C
    echo [ERROR] Failed to install OpenCV
    pause
    exit /b 1
)
echo [OK] OpenCV installed
echo.

REM ============================================================================
REM STEP 6: Install remaining dependencies
REM ============================================================================
echo [STEP 6/7] Installing remaining dependencies...
pip install -r requirements.txt --no-deps
if errorlevel 1 (
    color 0C
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo [OK] All dependencies installed
echo.

REM ============================================================================
REM STEP 7: Verify installation
REM ============================================================================
echo [STEP 7/7] Verifying installation...
python -c "import numpy; import cv2; import PyQt6; print('All imports OK')" >nul 2>&1
if errorlevel 1 (
    color 0C
    echo [ERROR] Import verification failed
    pause
    exit /b 1
)
echo [OK] All imports verified
echo.

REM ============================================================================
REM SUCCESS - Launch SafwaanBuddy
REM ============================================================================
color 0A
echo ========================================================================
echo.
echo     INSTALLATION COMPLETE!
echo     Launching SafwaanBuddy HYPER ULTIMATE...
echo.
echo ========================================================================
echo.
timeout /t 2 >nul

REM Launch SafwaanBuddy
python safwaan_hyper_ultimate.py

REM If launch fails, show error
if errorlevel 1 (
    color 0C
    echo.
    echo ========================================================================
    echo [ERROR] SafwaanBuddy failed to start
    echo ========================================================================
    echo.
    echo Please check the error messages above
    pause
    exit /b 1
)

exit /b 0