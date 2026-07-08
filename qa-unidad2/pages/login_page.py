"""
Page Object: pantalla de login de Nextcloud (módulo M2 — Auth).

Selectores verificados contra el código fuente real del componente Vue
core/src/components/login/LoginForm.vue y LoginButton.vue (v30.0.0, el mismo
tag que usamos en la instancia local de docker-compose):
  - input#user (name="user")            -> NcTextField id="user"
  - input#password (name="password")    -> NcPasswordField id="password"
  - button[data-login-form-submit]      -> atributo puesto en LoginButton, se
                                            propaga al <button type="submit"> raíz
  - #content (core/templates/layout.user.php línea 84) -> SOLO existe en el
    layout autenticado. OJO: #header existe TAMBIÉN en layout.guest.php (el
    de /login), así que NO sirve como marcador de sesión iniciada -- se
    detectó este falso positivo corriendo la suite real contra el docker
    local y se corrigió aquí.
  - .input-field__helper-text-message--error -> confirmado disparando un
    login fallido real contra el docker local y volcando driver.page_source:
    <p id="inputeynwk-helper-text" class="input-field__helper-text-message
    input-field__helper-text-message--error">Wrong login or password.</p>
    (el id "inputeynwk-..." es aleatorio por render, no usarlo). Se deja
    .notecard--error como fallback por si el error viene de otro flujo
    (p.ej. apacheAuthFailed, que se muestra como NcNoteCard en vez de
    helper-text del campo password).
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    USER_INPUT = (By.ID, "user")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[data-login-form-submit], button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".input-field__helper-text-message--error, .notecard--error")
    LOGGED_IN_MARKER = (By.ID, "content")  # solo existe en layout.user.php (autenticado)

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
