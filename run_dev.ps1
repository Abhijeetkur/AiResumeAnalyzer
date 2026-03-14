Write-Host "Starting AI Resume Analyzer Stack..." -ForegroundColor Cyan

# Start FastAPI Backend
Write-Host "Starting FastAPI Backend on port 8000..." -ForegroundColor Green
Start-Process -NoNewWindow -FilePath ".\venv\Scripts\uvicorn.exe" -ArgumentList "backend.main:app", "--reload", "--host", "127.0.0.1", "--port", "8000"

# Start Vite React Frontend
Write-Host "Starting Vite Frontend on port 5173..." -ForegroundColor Blue
Set-Location -Path ".\frontend"
npm run dev
