"""
Suite de verificación 2FA/TOTP.
Historias relacionadas (Unidad 1, M2): H2 "Activar 2FA (TOTP)", H3 "Verificar código 2FA al entrar".

Requiere que test_credentials incluya un totp_secret válido (misma semilla configurada
en la cuenta de prueba dentro de Nextcloud). Genera el código con pyotp en vez de
hardcodear uno (los códigos TOTP expiran cada 30s).
"""
import pytest
import pyotp
from pages.login_page import LoginPage
from pages.twofa_page import TwoFAPage


def _generar_codigo_totp(secret):
    if not secret:
        pytest.skip("Falta NEXTCLOUD_TEST_TOTP_SECRET en .env para probar 2FA")
    return pyotp.TOTP(secret).now()


def test_2fa_codigo_valido(driver, base_url, test_credentials):
    """Caso válido: código TOTP correcto -> acceso concedido."""
    login = LoginPage(driver, base_url).open_login()
    login.login(test_credentials["user"], test_credentials["password"])

    twofa = TwoFAPage(driver, base_url)
    codigo = _generar_codigo_totp(test_credentials["totp_secret"])
    twofa.submit_code(codigo)

    assert twofa.is_logged_in(), "No se concedió acceso con un código TOTP válido"


def test_2fa_codigo_incorrecto(driver, base_url, test_credentials):
    """Caso de error: código TOTP incorrecto -> se rechaza el acceso."""
    login = LoginPage(driver, base_url).open_login()
    login.login(test_credentials["user"], test_credentials["password"])

    twofa = TwoFAPage(driver, base_url)
    twofa.submit_code("000000")

    assert not twofa.is_logged_in()
    assert twofa.get_error_text() != ""
