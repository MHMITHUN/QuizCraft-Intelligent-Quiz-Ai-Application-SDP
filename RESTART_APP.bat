@echo off
echo ========================================
echo QUIZCRAFT - COMPLETE RESTART
echo ========================================
echo.

echo [1/4] Killing all Node.js processes...
taskkill /F /IM node.exe /T 2>nul
timeout /t 2 /nobreak >nul

echo [2/4] Clearing frontend cache...
cd /d "M:\Program all\QuizCraft SDP\frontend"
if exist node_modules\.cache rmdir /s /q node_modules\.cache
if exist .expo rmdir /s /q .expo
echo Frontend cache cleared!

echo [3/4] Starting Backend Server...
cd /d "M:\Program all\QuizCraft SDP\backend"
start "QuizCraft Backend" cmd /k "npm run dev"
timeout /t 5 /nobreak >nul

echo [4/4] Starting Frontend...
cd /d "M:\Program all\QuizCraft SDP\frontend"
start "QuizCraft Frontend" cmd /k "npm start"

echo.
echo ========================================
echo DONE! Two windows should open:
echo   1. Backend (port 5000)
echo   2. Frontend (Metro/Expo)
echo.
echo Wait for both to fully start, then test!
echo ========================================
pause
