@echo off
title Pokémon Collection Scanner – One Click

REM -----------------------------
REM Check for Python
REM -----------------------------
where python >nul 2>nul
if errorlevel 1 (
    echo Python is not installed.
    echo Please install Python 3.10 or newer from https://www.python.org/downloads/windows/
    pause
    exit
)

REM -----------------------------
REM Create virtual environment if missing
REM -----------------------------
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM -----------------------------
REM Activate virtual environment
REM -----------------------------
call venv\Scripts\activate

REM -----------------------------
REM Upgrade pip
REM -----------------------------
python -m pip install --upgrade pip

REM -----------------------------
REM Install dependencies
REM -----------------------------
pip install easyocr torch torchvision opencv-python-headless pillow pandas

REM -----------------------------
REM Run the app
REM -----------------------------
python app.py

pause
