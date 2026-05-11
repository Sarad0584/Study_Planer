@echo off
cd study-planner-agent
set PYTHONIOENCODING=utf-8

echo Starting Web Dashboard (Frontend) in a new window...
start cmd /k "cd study-planner-agent && set PYTHONIOENCODING=utf-8 && python app.py"

echo Waiting a moment for the server to initialize...
timeout /t 2 /nobreak >nul

echo Running Study Agent (Backend)...
python main.py

echo.
echo Process complete. Press any key to exit.
pause >nul
