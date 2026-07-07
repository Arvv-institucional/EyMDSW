"""
Page Object: pantalla de verificación 2FA/TOTP de Nextcloud (módulo M2 — Auth).

⚠️ Igual que login_page.py: confirma los selectores reales en tu instancia.
El challenge de TOTP en Nextcloud normalmente vive en /login/challenge/totp
y expone un input con name="challenge_token".
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage


class TwoFAPage(BasePage):
    TOTP_INPUT = (By.CSS_SELECTOR, "input[name='challenge_token'], #totp_token")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".warning, .error")
    LOGGED_IN_MARKER = (By.ID, "header")

    def submit_code(self, code):
        self.type_text(self.TOTP_INPUT, code)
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
