@echo off
chcp 65001 >nul
title Giáo Trình Omron ZEN - Server
echo ============================================
echo   ⚡ Giáo Trình Lập Trình Omron ZEN
echo   Starting Flask server...
echo ============================================
echo.
cd /d "%~dp0"
pip install -r requirements.txt -q 2>nul
echo.
echo   🌐 Truy cập: http://localhost:5000
echo.
python app.py
pause
