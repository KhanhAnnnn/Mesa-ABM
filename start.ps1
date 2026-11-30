$ErrorActionPreference = "Stop"

$RootDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PythonExe = Join-Path $RootDir ".venv\Scripts\python.exe"

if (-not (Test-Path $PythonExe)) {
    Write-Error "Virtual environment not found at $PythonExe. Please create .venv and install requirements.txt first."
    exit 1
}

Write-Host "Starting FastAPI Backend at http://127.0.0.1:8010 ..." -ForegroundColor Cyan
$BackendJob = Start-Process -FilePath $PythonExe -ArgumentList "-m uvicorn backend.main:app --host 127.0.0.1 --port 8010" -WorkingDirectory $RootDir -PassThru

Start-Sleep -Seconds 2

Write-Host "Starting React Frontend at http://localhost:5175 ..." -ForegroundColor Green
$FrontendDir = Join-Path $RootDir "frontend"
$FrontendJob = Start-Process -FilePath "npm.cmd" -ArgumentList "run dev" -WorkingDirectory $FrontendDir -PassThru

Write-Host "Both servers are starting:" -ForegroundColor Yellow
Write-Host "  Backend API : http://127.0.0.1:8010/docs"
Write-Host "  Frontend UI : http://localhost:5175"
Write-Host "Press Ctrl+C to stop monitoring (close spawned windows to stop servers)."

Wait-Process -Id $BackendJob.Id, $FrontendJob.Id
