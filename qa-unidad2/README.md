# Nextcloud QA — Examen Práctico Unidad 2 (EMDS)

**Equipo Arvizu · Grupo C · E-EMDS-2**
Proyecto base: Nextcloud (`github.com/nextcloud/server`, tag `v30.0.0`)
Módulo bajo prueba: **M2 — Autenticación / 2FA** (mismo módulo estimado en Unidad 1)

Este repo es el andamiaje (scaffolding) listo para empezar el trabajo real del examen
práctico de Unidad 2: Selenium (Parte A) + SonarQube (Parte B) + evidencias (Parte C).
**No sustituye el trabajo del examen** — te deja la estructura, el fixture del driver,
2 Page Objects base y ejemplos de prueba ya conectados, para que inviertas tu tiempo en
lo que sí requiere criterio: escribir los casos reales contra tu instancia, correr el
análisis y corregir issues de verdad.

## Estructura

```
nextcloud-qa-u2/
├── conftest.py                  # Fixture del driver (Selenium) + config por .env
├── pages/
│   ├── base_page.py             # Métodos comunes (esperas explícitas, no time.sleep)
│   ├── login_page.py            # POM: pantalla de login
│   └── twofa_page.py            # POM: pantalla de verificación 2FA/TOTP
├── tests/
│   ├── test_login.py            # Casos válidos/frontera/error + 1 parametrizado
│   └── test_2fa.py              # Flujo de verificación 2FA
├── docs/
│   └── EVIDENCIAS_TEMPLATE.md   # Plantilla numerada para el PDF de evidencias (Parte C)
├── reports/                     # Salida de pytest-html y coverage.xml (gitignored)
├── sonar-project.properties     # Config base para el análisis en SonarQube
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
└── .github/workflows/ci.yml     # Bonus: pipeline de CI (+5 pts)
```

## Cómo integrar esto en tu fork de Nextcloud (ya clonado)

Ya clonaste `nextcloud/server` completo y estás en el tag `v30.0.0` (detached HEAD).
No necesitas descargar nada aparte ni copiar carpetas a mano — solo:

```bash
# 1. Fork nextcloud/server a tu cuenta de GitHub (botón "Fork" en github.com/nextcloud/server)
#    y agrega a tu equipo como colaboradores en Settings -> Collaborators de ese fork.

# 2. En tu clon local, apunta el remoto a TU fork (no al original, no puedes pushear ahí)
git remote set-url origin https://github.com/<tu-usuario>/server.git

# 3. Crea una rama real a partir del punto donde estás (v30.0.0), ya que detached HEAD
#    no se puede pushear directamente
git switch -c qa-unidad2

# 4. Extrae este zip DENTRO de tu clon, en una carpeta nueva llamada qa-unidad2/
#    (queda junto a apps/, lib/, core/, etc. de Nextcloud)

# 5. Mueve sonar-project.properties de qa-unidad2/ a la RAÍZ del repo (junto a apps/)
mv qa-unidad2/sonar-project.properties ./sonar-project.properties

# 6. Commit y push de tu rama
git add .
git commit -m "feat: scaffold QA Unidad 2 (Selenium + SonarQube) sobre M2 Auth/2FA"
git push -u origin qa-unidad2
```

Con esto tu "repositorio del proyecto seleccionado en la Unidad 1" (línea 3 del examen)
es literalmente tu fork de Nextcloud, con historial real desde el proyecto original +
tus commits de equipo encima. Cero necesidad de repo aparte ni de copiar snapshots.

## Setup del entorno de pruebas (Windows)

```powershell
cd qa-unidad2
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```
Edita `.env` con tu `NEXTCLOUD_BASE_URL` y credenciales de prueba, y corre `pytest`
desde dentro de `qa-unidad2\`.

## ⚠️ Cosas que TÚ debes verificar/completar (no las inventé, son las que cambian según tu instancia)

1. **Selectores reales**: `login_page.py` y `topbar_page.py` usan IDs/patrones comunes de
   Nextcloud (`#user`, `#password`, `#submit-form`, `#user-menu`, `a[href*='logout']`).
   Ábrelos con el inspector en tu staging v30.0.0 y confirma/ajusta.
2. **URL base y credenciales de un usuario de prueba normal** en `.env` (sin 2FA, para
   mantenerlo simple — no necesitas activar TOTP para cumplir la Parte A).
3. **Los 3 issues de SonarQube y sus antes/después** (Parte B, 12 pts): depende del
   análisis real, no puedo generarlo sin correrlo.
4. **Quality Gate Passed/Failed y el porqué** (Parte B, 4 pts): resultado real del tablero.
5. **Capturas numeradas y aportes por integrante** (Parte C): documento vivo, ver plantilla.

> `tests_opcional/test_2fa.py` queda fuera de la corrida normal de pytest (no está en
> `tests/`). Si te sobra tiempo al final y quieres el plus de probar 2FA, muévelo a
> `tests/` y activa TOTP en Nextcloud para sacar el secreto — pero no es requisito.

## Si activas el CI (bonus, +5 pts)

En GitHub: **Settings → Secrets and variables → Actions**, agrega:
`NEXTCLOUD_BASE_URL`, `NEXTCLOUD_TEST_USER`, `NEXTCLOUD_TEST_PASSWORD`,
`NEXTCLOUD_TEST_TOTP_SECRET`, `SONAR_TOKEN`, `SONAR_HOST_URL`.
Tu staging debe ser accesible desde el runner de GitHub (IP pública, túnel tipo
ngrok/Cloudflare Tunnel, o un self-hosted runner en tu propia red — recuerda que
manejas WireGuard en 3R, la misma lógica aplica aquí si tu Nextcloud vive detrás de VPN).

## Mapeo rápido a la rúbrica

| Parte | Dónde vive en este repo |
|---|---|
| A.1 Estructura `pages/`+`tests/`+`conftest.py` | ✅ ya está |
| A.2 ≥2 POM | ✅ `login_page.py`, `topbar_page.py` |
| A.3 ≥5 pruebas con `WebDriverWait` | ✅ 6 en `test_login.py` + 2 en `test_session.py` |
| A.4 ≥1 `@pytest.mark.parametrize` | ✅ en `test_login.py` |
| A.5 Reporte HTML en verde | `pytest --html=reports/report.html --self-contained-html` |
| B.1 `sonar-project.properties` + captura | ✅ config base, falta correrlo y capturar |
| B.2–B.4 Dimensiones, issues, coverage, Quality Gate | Pendiente — requiere análisis real |
| C | Ver `docs/EVIDENCIAS_TEMPLATE.md` |
| Bonus CI | ✅ `.github/workflows/ci.yml` |
