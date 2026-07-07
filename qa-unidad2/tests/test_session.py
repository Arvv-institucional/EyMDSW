"""
Suite de sesión — usa el segundo POM (TopBarPage) para cubrir A.2 sin depender de 2FA.
"""
from pages.login_page import LoginPage
from pages.topbar_page import TopBarPage


def test_menu_usuario_muestra_logout(driver, base_url, test_credentials):
    """Tras login, el menú de usuario debe mostrar la opción de cerrar sesión."""
    login = LoginPage(driver, base_url).open_login()
    login.login(test_credentials["user"], test_credentials["password"])
    assert login.is_logged_in()

    topbar = TopBarPage(driver, base_url)
    assert topbar.logout_link_visible()


def test_logout_redirige_a_login(driver, base_url, test_credentials):
    """Cerrar sesión debe regresar a la pantalla de login."""
    login = LoginPage(driver, base_url).open_login()
    login.login(test_credentials["user"], test_credentials["password"])
    assert login.is_logged_in()

    topbar = TopBarPage(driver, base_url)
    topbar.logout()
    topbar.wait_url_contains("login")
