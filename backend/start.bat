@echo off
REM Start Shopify QA Backend
REM Double-click to run

echo.
echo =========================================
echo   Shopify QA Backend
echo =========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found
    pause
    exit /b 1
)

REM Check FastAPI
python -c "import fastapi" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Start server
echo Starting server...
echo.
python main.py

pause
