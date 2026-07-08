@echo off
cd /d "%~dp0"
echo Levantando Nextcloud local con docker compose...
docker compose up -d
echo.
echo Listo. Revisa el estado con: docker compose ps
echo Nextcloud deberia responder en http://localhost:8080 en 1-2 minutos.
pause
