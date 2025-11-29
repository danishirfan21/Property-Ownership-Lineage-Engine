@echo off
REM Quick start script for Property Ownership Lineage Engine (Windows)

echo 🏗️  Property Ownership Lineage Engine - Quick Start
echo ==================================================

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Check if .env exists
if not exist ".env" (
    echo Creating .env from .env.example...
    copy .env.example .env
    echo ⚠️  Please edit .env with your Neo4j credentials
    exit /b 1
)

REM Start application
echo Starting FastAPI server...
echo API will be available at: http://localhost:8000
echo Swagger docs: http://localhost:8000/docs
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
