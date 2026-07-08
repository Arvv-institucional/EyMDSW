@echo off
cd /d "%~dp0"
echo Reiniciando Nextcloud con datos limpios (borra el contador de bruteforce)...
docker compose down -v
docker compose up -d
echo.
echo Listo. Espera 1-2 min antes de correr pytest de nuevo.
exit
