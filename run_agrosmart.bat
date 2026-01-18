@echo off
echo Starting AgroSmart...

:: Start Backend
echo Starting Node.js Backend...
start "AgroSmart Backend" cmd /k "cd backend && node server.js"

:: Start Frontend
echo Starting React Frontend...
start "AgroSmart Frontend" cmd /k "cd frontend && npm run dev"

:: Open Browser
echo Opening Application...
timeout /t 5 >nul
start http://localhost:5173

echo AgroSmart is running!
echo Backend: http://localhost:5000
echo Frontend: http://localhost:5173
pause
