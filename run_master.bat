@echo off
color 0B
title SafwaanBuddy MASTER Edition
echo.
echo ========================================
echo   SafwaanBuddy MASTER Edition
echo   Enterprise-Grade AI Assistant
echo ========================================
echo.
echo Starting MASTER with ALL features...
echo Premium Hologram UI Loading...
echo.

python safwaan_master.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo   Error occurred!
    echo ========================================
    echo.
    echo Please check safwaan_master.log
    echo.
)

pause