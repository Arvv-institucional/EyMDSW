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

Datos reales tomados del dashboard de SonarQube local (Community Build 26.6.0.123539,
`http://localhost:9000/dashboard?id=equipo-arvizu_nextcloud-qa-u2`) tras el análisis del
2026-07-08. Alcance analizado: `apps/twofactor_backupcodes`, `lib/private/Authentication`
y `qa-unidad2/` (pages, tests, conftest). 4.2k líneas de código.

| Dimensión | Rating | Nota |
|---|---|---|
| Reliability | A | 0 bugs / 0 issues abiertos |
| Security | A | 0 vulnerabilidades / 0 issues abiertos |
| Maintainability | A | 143 code smells abiertos (todos MINOR/CRITICAL, ningún BLOCKER) |
| Coverage | 4.6% | Ver nota en 2.4 |
| Duplications | 0.7% | Sobre 7.2k líneas |

**2.3 Issues analizados (≥3, corregidos ≥2)**

| # | Tipo | Severidad | Regla | Archivo / Línea | Corregido | Antes | Después |
|---|------|-----------|-------|-------|-----------|-------|---------|
| 1 | Code Smell | CRITICAL | php:S6600 | `lib/private/Authentication/TwoFactorAuth/Manager.php:132` | Sí | `return ($provider instanceof IActivatableAtLogin);` | `return $provider instanceof IActivatableAtLogin;` |
| 2 | Code Smell | MINOR | php:S1481 | `apps/twofactor_backupcodes/lib/Service/BackupCodeStorage.php:55-57` | Sí | `foreach (range(1, min([$number, 20])) as $i) {` (variable `$i` sin usar) | `for ($generated = 0; $generated < $codesToGenerate; $generated++) {` (sin variable muerta) |
| 3 | Code Smell | CRITICAL | php:S1192 | `lib/private/Authentication/Token/PublicKeyTokenProvider.php` (7 ocurrencias: líneas 237, 307, 315, 336, 352, 377, 500) | Sí | `throw new InvalidTokenException("Invalid token type");` repetido 7 veces (literal duplicado) | Literal movido a `private const ERROR_INVALID_TOKEN_TYPE = 'Invalid token type';` y las 7 ocurrencias reemplazadas por `self::ERROR_INVALID_TOKEN_TYPE` |

Verificado vía API de SonarQube (`/api/issues/search`): el conteo total de issues abiertos
bajó de 146 a 143 tras aplicar las 3 correcciones, y los mensajes específicos de cada regla
ya no aparecen en los resultados.

**2.4 Cobertura** — 4.6% a nivel de proyecto completo (1,538 líneas a cubrir, 1,467 sin cubrir),
conectado desde `qa-unidad2/reports/coverage.xml` (generado por pytest-cov y ajustado vía
`.coveragerc` con `relative_files = True`). Este porcentaje es bajo porque el alcance de
SonarQube incluye código de producción PHP (`lib/private/Authentication`,
`apps/twofactor_backupcodes`) que no tiene pruebas unitarias — la suite Selenium es E2E y
solo instrumenta cobertura sobre el framework Python de pruebas (`qa-unidad2/pages/`), que
por sí solo alcanza 76.34% (`base_page.py` 97%, `login_page.py` 100%, `topbar_page.py` 89%,
`twofa_page.py` 0%).

**2.5 Quality Gate** — **Passed** (Quality Gate "Sonar way", condiciones sobre New Code:
`new_coverage < 80%`, `new_duplicated_lines_density > 3%`, `new_violations > 0`). Al ser el
primer análisis del proyecto (sin versión previa para comparar "new code"), SonarQube marca
`ignoredConditions: true` y las 3 condiciones quedan en OK automáticamente
(`new_violations: 0`, `new_duplicated_lines_density: 0.0`). El estado general del proyecto
(Overall Code) muestra 0 bugs, 0 vulnerabilidades y 143 code smells, ninguno BLOCKER, por lo
que el resultado es consistente con un proyecto saludable en las dimensiones evaluadas.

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
