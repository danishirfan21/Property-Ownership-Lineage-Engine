#!/bin/bash
# Quick start script for Property Ownership Lineage Engine

set -e

echo "🏗️  Property Ownership Lineage Engine - Quick Start"
echo "=================================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo "⚠️  Please edit .env with your Neo4j credentials"
    exit 1
fi

# Start application
echo "Starting FastAPI server..."
echo "API will be available at: http://localhost:8000"
echo "Swagger docs: http://localhost:8000/docs"
echo ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
