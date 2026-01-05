@echo off
title SafwaanBuddy - Edition Launcher
color 0B
mode con: cols=100 lines=35

:menu
cls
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
echo                         EDITION LAUNCHER
echo.
echo ================================================================================
echo.
echo Select your edition:
echo.
echo   [1] ⭐ Standard Edition
echo       - 27 commands, 4 personalities
echo       - Perfect for beginners
echo       - RAM: 2GB minimum
echo.
echo   [2] 🔥 ULTIMATE Edition
echo       - 29 commands, 6 personalities, realistic voice
echo       - Advanced automation
echo       - RAM: 4GB minimum
echo.
echo   [3] 💎 PRO MAX Edition
echo       - 45+ commands, vision AI, focus mode
echo       - Code generation, image analysis
echo       - RAM: 8GB recommended
echo.
echo   [4] 🏆 MASTER Edition (RECOMMENDED!)
echo       - 50+ commands, premium 3D UI
echo       - Enterprise-grade, all features
echo       - RAM: 8GB recommended
echo.
echo   [5] 🔧 Run Setup/Installation
echo   [6] ✅ Verify Setup
echo   [7] 📚 Open Documentation
echo   [8] ❌ Exit
echo.
echo ================================================================================
echo.
set /p CHOICE="Enter your choice (1-8): "

if "%CHOICE%"=="1" goto standard
if "%CHOICE%"=="2" goto ultimate
if "%CHOICE%"=="3" goto promax
if "%CHOICE%"=="4" goto master
if "%CHOICE%"=="5" goto setup
if "%CHOICE%"=="6" goto verify
if "%CHOICE%"=="7" goto docs
if "%CHOICE%"=="8" goto exit

echo.
echo Invalid choice! Please enter 1-8.
timeout /t 2 >nul
goto menu

:standard
cls
echo.
echo ================================================================================
echo                    Launching Standard Edition
echo ================================================================================
echo.
python main.py
goto end

:ultimate
cls
echo.
echo ================================================================================
echo                    Launching ULTIMATE Edition
echo ================================================================================
echo.
python safwaan_ultimate.py
goto end

:promax
cls
echo.
echo ================================================================================
echo                    Launching PRO MAX Edition
echo ================================================================================
echo.
python safwaan_pro_max.py
goto end

:master
cls
echo.
echo ================================================================================
echo                    Launching MASTER Edition
echo ================================================================================
echo.
python safwaan_master.py
goto end

:setup
cls
echo.
echo ================================================================================
echo                    Running Complete Setup
echo ================================================================================
echo.
call SETUP_EVERYTHING.bat
goto menu

:verify
cls
echo.
echo ================================================================================
echo                    Verifying Setup
echo ================================================================================
echo.
python verify_setup.py
echo.
pause
goto menu

:docs
cls
echo.
echo ================================================================================
echo                    Opening Documentation
echo ================================================================================
echo.
echo Available documentation:
echo.
echo   [1] START_HERE.md - Quick start guide
echo   [2] FINAL_README.md - Complete overview
echo   [3] COMPLETE_INSTALLATION_GUIDE.md - Installation help
echo   [4] ALL_EDITIONS_COMPARISON.md - Compare editions
echo   [5] MASTER_EDITION.md - MASTER features
echo   [6] Back to main menu
echo.
set /p DOC="Select document (1-6): "

if "%DOC%"=="1" start START_HERE.md
if "%DOC%"=="2" start FINAL_README.md
if "%DOC%"=="3" start COMPLETE_INSTALLATION_GUIDE.md
if "%DOC%"=="4" start ALL_EDITIONS_COMPARISON.md
if "%DOC%"=="5" start MASTER_EDITION.md
if "%DOC%"=="6" goto menu

timeout /t 2 >nul
goto docs

:exit
cls
echo.
echo ================================================================================
echo                    Thank you for using SafwaanBuddy!
echo ================================================================================
echo.
echo Visit our documentation for help and advanced features.
echo.
timeout /t 2 >nul
exit /b 0

:end
echo.
echo ================================================================================
echo.
echo SafwaanBuddy has closed.
echo.
choice /C YN /M "Return to menu"
if errorlevel 2 exit /b 0
goto menu