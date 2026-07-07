"""
Suite de login — cubre A.3 (≥5 pruebas: válidas, frontera, error, con WebDriverWait)
y A.4 (≥1 prueba data-driven con @pytest.mark.parametrize).

Historia de usuario relacionada (Unidad 1, M2): H1 "Iniciar sesión usuario+contraseña".
"""
import pytest
from pages.login_page import LoginPage


def test_login_valido(driver, base_url, test_credentials):
    """Caso válido: credenciales correctas -> llega al dashboard."""
    page = LoginPage(driver, base_url).open_login()
    page.login(test_credentials["user"], test_credentials["password"])
    assert page.is_logged_in(), "No se llegó al dashboard con credenciales válidas"


def test_login_password_incorrecto(driver, base_url, test_credentials):
    """Caso de error: password incorrecto -> mensaje de error, sin acceso."""
    page = LoginPage(driver, base_url).open_login()
    page.login(test_credentials["user"], "password_incorrecto_123")
    assert not page.is_logged_in()
    assert page.get_error_text() != ""


def test_login_usuario_inexistente(driver, base_url):
    """Caso de error: usuario que no existe -> mensaje de error genérico
    (Nextcloud no debe revelar si el usuario existe o no; ver R1 en la matriz de riesgos)."""
    page = LoginPage(driver, base_url).open_login()
    page.login("usuario_que_no_existe_qa", "cualquier_password")
    assert not page.is_logged_in()
    assert page.get_error_text() != ""


def test_login_campos_vacios(driver, base_url):
    """Caso de frontera: submit sin llenar nada -> el form no debe enviar / debe marcar error."""
    page = LoginPage(driver, base_url).open_login()
    page.login("", "")
    assert not page.is_logged_in()


@pytest.mark.boundary
def test_login_usuario_longitud_maxima(driver, base_url, test_credentials):
    """Caso de frontera: usuario con longitud extrema (ver límites de OCP API en Nextcloud).
    Ajusta el valor según el límite real que documentes en tu análisis de código (Parte B)."""
    usuario_largo = "a" * 255
    page = LoginPage(driver, base_url).open_login()
    page.login(usuario_largo, test_credentials["password"])
    assert not page.is_logged_in()


@pytest.mark.parametrize(
    "usuario,password,resultado_esperado",
    [
        pytest.param("", "algo", False, id="usuario_vacio"),
        pytest.param("algo", "", False, id="password_vacio"),
        pytest.param("admin' OR '1'='1", "x", False, id="intento_sqli_en_usuario"),
        pytest.param("<script>alert(1)</script>", "x", False, id="intento_xss_en_usuario"),
    ],
)
def test_login_data_driven_entradas_invalidas(
    driver, base_url, usuario, password, resultado_esperado
):
    """A.4 — prueba data-driven: variantes de entradas inválidas/maliciosas en el form de login.
    Relevante para la característica Seguridad (ALTA) del análisis ISO/IEC 25010 de Unidad 1."""
    page = LoginPage(driver, base_url).open_login()
    page.login(usuario, password)
    assert page.is_logged_in() == resultado_esperado
