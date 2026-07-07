"""
Page Object: barra superior de Nextcloud (menú de usuario / logout).
Segundo POM — no depende de 2FA, solo de una sesión ya iniciada.

⚠️ Igual que login_page.py: verifica el selector del trigger del menú con el
inspector en tu instancia real. El link de logout se busca por href porque
contiene "/logout" sin importar el idioma de la interfaz (más robusto que
buscar el texto "Cerrar sesión"/"Log out").
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage


class TopBarPage(BasePage):
    USER_MENU_TRIGGER = (By.ID, "user-menu")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a[href*='logout']")

    def open_user_menu(self):
        self.click(self.USER_MENU_TRIGGER)
        return self

    def logout(self):
        self.open_user_menu()
        self.click(self.LOGOUT_LINK)
        return self

    def logout_link_visible(self):
        try:
            self.wait_visible(self.LOGOUT_LINK, timeout=5)
            return True
        except Exception:
            return False
