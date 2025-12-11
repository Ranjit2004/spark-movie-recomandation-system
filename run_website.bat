@echo off
REM Movie Recommendation Website Runner Script for Windows

echo Movie Recommendation Website
echo ==========================

echo Checking if Node.js is installed...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Node.js could not be found. Please install Node.js to run this website.
    echo Download from https://nodejs.org/
    pause
    exit /b 1
)

echo Starting the Movie Recommendation Website server...
echo.
echo The website will be available at http://127.0.0.1:3000
echo Press Ctrl+C to stop the server
echo.

node server.js

pause