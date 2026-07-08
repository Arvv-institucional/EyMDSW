"""
Clase base para todos los Page Objects.
Centraliza esperas explícitas (WebDriverWait) — está PROHIBIDO usar time.sleep
según la rúbrica (Parte A.3).
"""
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT = 10


class BasePage:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def open(self, path=""):
        self.driver.get(f"{self.base_url}{path}")

    def wait_visible(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_url_contains(self, fragment, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_contains(fragment)
        )

    def wait_text_present(self, locator, text, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(locator, text)
        )

    def type_text(self, locator, text, timeout=DEFAULT_TIMEOUT):
        el = self.wait_visible(locator, timeout)
        el.clear()
        el.send_keys(text)
        return el

    def click(self, locator, timeout=DEFAULT_TIMEOUT):
        el = self.wait_clickable(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        try:
            el.click()
        except ElementClickInterceptedException:
            # Header/menús con animación pueden tapar el elemento un instante.
            # Reintenta con un click nativo vía JS, que ignora la capa que intercepta.
            self.driver.execute_script("arguments[0].click();", el)
        return el
