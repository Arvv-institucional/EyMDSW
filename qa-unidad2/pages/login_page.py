"""
Page Object: pantalla de login de Nextcloud (módulo M2 — Auth).

⚠️ VERIFICA ESTOS SELECTORES contra tu staging v30.0.0 con el inspector del navegador
antes de confiar en ellos. Son los IDs que Nextcloud ha usado de forma estable en su
login.html, pero pueden variar por tema/versión/apps instaladas.
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    USER_INPUT = (By.ID, "user")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "#submit-form, button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".warning, .login-form-invalid, #password-input .warning")
    LOGGED_IN_MARKER = (By.ID, "header")  # aparece en el dashboard tras login exitoso

    def open_login(self):
        self.open("/login")
        return self

    def login(self, username, password):
        self.type_text(self.USER_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)
        return self

    def get_error_text(self):
        return self.wait_visible(self.ERROR_MESSAGE).text

    def is_logged_in(self):
        try:
            self.wait_visible(self.LOGGED_IN_MARKER, timeout=8)
            return True
        except Exception:
            return False
