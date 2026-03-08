#!/usr/bin/env powershell
# Run this script to start both backend and frontend

# Colors
$Success = "Green"
$Error = "Red"
$Info = "Cyan"

Write-Host "🎫 Event Ticket Booking System - Startup Script" -ForegroundColor $Info
Write-Host "================================================" -ForegroundColor $Info
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor $Info
python --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python is not installed" -ForegroundColor $Error
    exit 1
}

# Check if pip is available
Write-Host "Checking pip..." -ForegroundColor $Info
pip --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ pip is not installed" -ForegroundColor $Error
    exit 1
}

Write-Host ""
Write-Host "✅ Prerequisites check passed!" -ForegroundColor $Success
Write-Host ""

# Backend setup
Write-Host "Setting up Backend..." -ForegroundColor $Info
Write-Host "--------------------" -ForegroundColor $Info

Set-Location ".\backend"

if (-Not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor $Info
    python -m venv venv
}

Write-Host "Activating virtual environment..." -ForegroundColor $Info
& ".\venv\Scripts\Activate.ps1"

Write-Host "Installing backend dependencies..." -ForegroundColor $Info
pip install -r requirements.txt

Set-Location ".."
Write-Host "✅ Backend setup complete!" -ForegroundColor $Success
Write-Host ""

# Frontend setup
Write-Host "Setting up Frontend..." -ForegroundColor $Info
Write-Host "---------------------" -ForegroundColor $Info

Set-Location ".\frontend"

if (-Not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor $Info
    python -m venv venv
}

Write-Host "Activating virtual environment..." -ForegroundColor $Info
& ".\venv\Scripts\Activate.ps1"

Write-Host "Installing frontend dependencies..." -ForegroundColor $Info
pip install -r requirements.txt

Set-Location ".."
Write-Host "✅ Frontend setup complete!" -ForegroundColor $Success
Write-Host ""

Write-Host "================================================" -ForegroundColor $Info
Write-Host "🚀 Setup Complete!" -ForegroundColor $Success
Write-Host ""
Write-Host "To start the application:" -ForegroundColor $Info
Write-Host ""
Write-Host "Terminal 1 (Backend):" -ForegroundColor $Info
Write-Host "  cd backend" -ForegroundColor $Info
Write-Host "  .\\venv\\Scripts\\Activate.ps1" -ForegroundColor $Info
Write-Host "  uvicorn app.main:app --reload --host 0.0.0.0 --port 8000" -ForegroundColor $Info
Write-Host ""
Write-Host "Terminal 2 (Frontend):" -ForegroundColor $Info
Write-Host "  cd frontend" -ForegroundColor $Info
Write-Host "  .\\venv\\Scripts\\Activate.ps1" -ForegroundColor $Info
Write-Host "  streamlit run app.py" -ForegroundColor $Info
Write-Host ""
Write-Host "Backend: http://localhost:8000" -ForegroundColor $Info
Write-Host "Frontend: http://localhost:8501" -ForegroundColor $Info
Write-Host "API Docs: http://localhost:8000/docs" -ForegroundColor $Info
Write-Host ""
Write-Host "================================================" -ForegroundColor $Info
