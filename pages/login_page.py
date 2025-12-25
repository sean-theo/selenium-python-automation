from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.USERNAME_INPUT = (By.ID, "user-name")
        self.PASSWORD_INPUT = (By.ID, "password")
        self.LOGIN_BUTTON = (By.ID, "login-button")
        self.ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def load(self):
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username, password):
        self.wait.until((EC.visibility_of_element_located(self.USERNAME_INPUT))).send_keys(username)
        self.wait.until((EC.visibility_of_element_located(self.PASSWORD_INPUT))).send_keys(password)
        self.wait.until((EC.element_to_be_clickable(self.LOGIN_BUTTON))).click()

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )