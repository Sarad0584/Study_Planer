# run_all.ps1
cd study-planner-agent
$env:PYTHONIOENCODING="utf-8"

Write-Host "Starting Web Dashboard (Frontend) in a new window..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit -Command `"cd study-planner-agent; `$env:PYTHONIOENCODING='utf-8'; python app.py`""

Write-Host "Waiting a moment for the server to initialize..." -ForegroundColor Yellow
Start-Sleep -Seconds 2

Write-Host "Running Study Agent (Backend)..." -ForegroundColor Green
python main.py
