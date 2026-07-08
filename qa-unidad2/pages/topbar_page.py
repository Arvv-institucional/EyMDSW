"""
Page Object: barra superior de Nextcloud (menú de usuario / logout).
Segundo POM — no depende de 2FA, solo de una sesión ya iniciada.

Fuente verificada corriendo la suite real contra el docker local y
volcando driver.page_source antes/después de un click (ver
debug_error_html.py, ya borrado tras usarlo):
- El botón trigger SÍ tiene id="header-menu-user-menu" (confirma la
  hipótesis inicial sacada de AccountMenu.vue). Vive dentro del punto de
  montaje `<div id="user-menu">` de core/templates/layout.user.php.
- Al hacer click aparece la clase "header-menu--opened" y se confirma
  <a id="logout" href="/logout?requesttoken=...">Log out</a> dentro del
  menú -- selector real, no inventado.
- Un selector combinado `#header-menu-user-menu, #user-menu` es riesgoso
  porque en orden de documento el <div id="user-menu"> (contenedor vacío)
  aparece antes que el <button>, y Selenium puede resolver el div en vez
  del botón -> ElementClickInterceptedException. Por eso se prioriza el
  id real del botón.

El logout es un <a> generado desde lib/private/NavigationManager.php
con id 'logout' y href = OC_User::getLogoutUrl(). Se busca por href
porque contiene "/logout" sin importar el idioma de la interfaz (más
robusto que buscar el texto "Cerrar sesión"/"Log out").
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage


class TopBarPage(BasePage):
    USER_MENU_TRIGGER = (By.CSS_SELECTOR, "#header-menu-user-menu, #user-menu button")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a[href*='logout']")

    def open_user_menu(self):
        self.click(self.USER_MENU_TRIGGER)
        return self

    def logout(self):
        self.open_user_menu()
        self.click(self.LOGOUT_LINK)
        return self

    def logout_link_visible(self):
        """El link de logout vive dentro del menú de usuario, que está
        colapsado hasta que se hace click en el trigger (comprobado con
        page_source: el <a id="logout"> existe en el DOM pero con el menú
        cerrado no es visible -- por eso hay que abrir el menú antes de
        comprobar visibilidad, si todavía no está abierto)."""
        try:
            self.open_user_menu()
            self.wait_visible(self.LOGOUT_LINK, timeout=10)
            return True
        except Exception:
            return False
