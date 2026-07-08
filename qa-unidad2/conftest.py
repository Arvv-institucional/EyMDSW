"""
Fixture central del driver de Selenium.
Requisito A.1 de la rúbrica: conftest.py con el fixture del driver.

Nota: se usa Microsoft Edge (Chromium) en vez de Google Chrome porque esta
máquina no tiene Chrome instalado. Edge es Chromium por debajo, así que la
API de Selenium (Options, Service, esperas, etc.) es prácticamente idéntica;
si el equipo corre esto en otra máquina con Chrome, basta con volver a
`from selenium.webdriver.chrome.options import Options` /
`webdriver.Chrome` / `ChromeDriverManager`.
"""
import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager

load_dotenv()


@pytest.fixture(scope="function")
def driver():
    """
    Entrega un WebDriver de Edge nuevo por cada prueba (aislamiento entre tests).
    Headless controlado por SELENIUM_HEADLESS en .env (útil para CI).
    """
    options = Options()
    if os.getenv("SELENIUM_HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,768")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--ignore-certificate-errors")  # útil si tu staging usa cert autofirmado

    service = Service(EdgeChromiumDriverManager().install())
    drv = webdriver.Edge(service=service, options=options)
    drv.implicitly_wait(0)  # forzamos esperas explícitas (WebDriverWait), no implícitas

    yield drv

    drv.quit()


@pytest.fixture(scope="session")
def base_url():
    url = os.getenv("NEXTCLOUD_BASE_URL")
    if not url:
        pytest.fail("Falta NEXTCLOUD_BASE_URL en tu .env (copia .env.example)")
    return url.rstrip("/")


@pytest.fixture(scope="session")
def test_credentials():
    return {
        "user": os.getenv("NEXTCLOUD_TEST_USER"),
        "password": os.getenv("NEXTCLOUD_TEST_PASSWORD"),
        "totp_secret": os.getenv("NEXTCLOUD_TEST_TOTP_SECRET"),
    }
