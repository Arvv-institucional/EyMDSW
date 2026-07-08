@echo off
cd /d "%~dp0"
echo === Corriendo analisis de SonarQube (local) sobre apps/twofactor_totp, lib/private/Authentication y qa-unidad2 ===
docker run --rm ^
  -e SONAR_HOST_URL=http://host.docker.internal:9000 ^
  -e SONAR_TOKEN=sqa_dfe8ce3bd667a4f45379929dcf331ff6df994388 ^
  -v "%cd%:/usr/src" ^
  sonarsource/sonar-scanner-cli
echo.
echo === Listo. Revisa http://localhost:9000 ===
pause
