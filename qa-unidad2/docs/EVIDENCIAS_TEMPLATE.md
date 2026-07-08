# Evidencias — Examen Práctico Unidad 2
**Equipo Arvizu · Grupo C · E-EMDS-2 · Proyecto: Nextcloud (v30.0.0, módulo M2)**

> Convierte este .md a PDF al final (pandoc, o Word/LibreOffice). Cada captura debe
> corresponder al historial real de Git — la rúbrica anula la sección si no coincide.

## 1. Parte A — Selenium

**1.1 Estructura del proyecto** — captura de la vista de carpetas (`pages/`, `tests/`, `conftest.py`).

**1.2 Page Objects** — captura de `login_page.py` y `twofa_page.py` (o los que agreguen).

**1.3 Suite de pruebas** — lista de los ≥5 casos con su tipo (válido/frontera/error).

| # | Prueba | Tipo | Resultado |
|---|--------|------|-----------|
| 1 | test_login_valido | Válido | PASSED |
| 2 | test_login_password_incorrecto | Error | PASSED |
| 3 | test_login_usuario_inexistente | Error | PASSED |
| 4 | test_login_campos_vacios | Frontera | PASSED |
| 5 | test_login_usuario_longitud_maxima | Frontera | PASSED |
| 6 | test_login_data_driven_entradas_invalidas[usuario_vacio] (parametrizado) | Data-driven | PASSED |
| 7 | test_login_data_driven_entradas_invalidas[password_vacio] (parametrizado) | Data-driven | PASSED |
| 8 | test_login_data_driven_entradas_invalidas[intento_sqli_en_usuario] (parametrizado) | Data-driven | PASSED |
| 9 | test_login_data_driven_entradas_invalidas[intento_xss_en_usuario] (parametrizado) | Data-driven | PASSED |
| 10 | test_menu_usuario_muestra_logout (test_session.py, 2do POM) | Válido | PASSED |
| 11 | test_logout_redirige_a_login (test_session.py, 2do POM) | Válido | PASSED |

**Total: 11/11 passed** en `205.88s`, corrido localmente contra Nextcloud v30.0.17 (docker,
tag equivalente a v30.0.0) el 2026-07-07. Cobertura de `pages/`: 76% total (`base_page.py`
97%, `login_page.py` 100%, `topbar_page.py` 89%, `twofa_page.py` 0% — no se usa en el MVP,
ver decisión de no probar 2FA en el brief).

**1.4 Reporte HTML** — captura de `reports/report.html` con la suite en verde.

## 2. Parte B — SonarQube

**2.1 Configuración y tablero** — captura de `sonar-project.properties` y del dashboard general.

**2.2 Las 5 dimensiones**

| Dimensión | Rating | Nota |
|---|---|---|
| Reliability | | |
| Security | | |
| Maintainability | | |
| Coverage | | |
| Duplications | | |

**2.3 Issues analizados (≥3, corregidos ≥2)**

| # | Tipo | Severidad | Regla | Línea | Corregido | Antes | Después |
|---|------|-----------|-------|-------|-----------|-------|---------|
| 1 | | | | | Sí/No | | |
| 2 | | | | | Sí/No | | |
| 3 | | | | | Sí/No | | |

**2.4 Cobertura** — captura del % de Coverage conectado desde `coverage.xml`.

**2.5 Quality Gate** — Passed / Failed y por qué (qué condición lo determinó).

## 3. Parte C — Análisis y aportes

**3.1 Breve análisis de deuda técnica** (relacionar con V(G) y Halstead de Unidad 1 si aplica).

**3.2 Aportes por integrante**

| Integrante | Rol | Aporte en esta unidad |
|---|---|---|
| Christopher Emilio Arvizu González | Líder de equipo | |
| Daniel Isacc Nava Pérez | QA Tester | |
| Jorge Emiliano Vidal Tavera | Developer | |
| Diego Salvador Pérez Carrillo | Documentador | |

## 4. Bonus — CI

Captura de una ejecución exitosa del workflow en GitHub Actions (pestaña Actions).
