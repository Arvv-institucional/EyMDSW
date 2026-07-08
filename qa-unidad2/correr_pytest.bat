@echo off
cd /d "%~dp0"
echo === Instalando dependencias ===
py -m pip install -r requirements.txt
echo.
echo === Corriendo pytest ===
py -m pytest
echo.
echo === Listo. Revisa reports\report.html y reports\coverage.xml ===
pause
