@echo off
title SafwaanBuddy - Ultimate Automated Installer
color 0B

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
echo                    ULTIMATE AUTOMATED INSTALLER
echo.
echo ================================================================================
echo.
echo This will install and configure EVERYTHING automatically!
echo.
echo Press any key to start...
pause >nul

python ULTIMATE_INSTALLER.py

if errorlevel 1 (
    echo.
    echo ================================================================================
    echo   Installation encountered issues
    echo ================================================================================
    echo.
    echo Please check the messages above for details.
    echo.
)

pause