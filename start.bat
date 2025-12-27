@echo off
echo ========================================
echo    YOLO Model Tester - Demarrage (sans .env)
echo ========================================
echo.

rem Use the script folder as the working directory
cd /d "%~dp0"

echo Demarrage du serveur backend (global Python)...
start cmd /k "cd /d "%~dp0backend" && python app.py"

echo.
echo Attente du demarrage du serveur (5 secondes)...
timeout /t 5 /nobreak >nul

echo.
echo Ouverture de l'interface web...
start "" "%~dp0frontend\index.html"

echo.
echo ========================================
echo    Application demarree (sans .env)!
echo ========================================
echo.
echo Backend: http://localhost:5000
echo Frontend: Ouvert dans votre navigateur
echo.
echo Appuyez sur une touche pour fermer cette fenetre...
pause >nul
