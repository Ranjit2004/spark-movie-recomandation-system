@echo off
REM Movie Recommendation System Demo Runner Script for Windows

echo Movie Recommendation System Demo
echo ===============================

echo This demo will run a simplified version of the movie recommendation system
echo using Python and scikit-learn, without requiring Apache Spark or SBT.
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python could not be found. Please install Python to run this demo.
    echo Download from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Running the movie recommendation demo...
echo.
python movie_recommendation_demo.py

echo.
echo Demo completed!
pause