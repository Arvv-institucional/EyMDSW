@echo off
cd /d "%~dp0"
echo === Instalando dependencias ===
py -m pip install -r requirements.txt
echo.
echo === Corriendo pytest ===
py -m pytest
echo.
echo === Ajustando ruta de coverage.xml para que SonarQube la resuelva bien ===
powershell -Command "(Get-Content reports\coverage.xml -Raw) -replace '<source>pages</source>', '<source>qa-unidad2/pages</source>' | Set-Content reports\coverage.xml"
echo.
echo === Listo. Revisa reports\report.html y reports\coverage.xml ===
pause
