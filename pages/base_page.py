from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

# for mobile QA automation - name should be base_screen
class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def find(self, locator): # а что будет - если не указать self ?
        return self.driver.find_element(*locator) # распаковка внутри скобок (распаковка кортежа )

    def click(self, locator):
        self.find(locator).click()

    def fill(self, locator, value):
        self.find(locator).clear()
        self.find(locator).send_keys(value) # что такое - lambda

    def get_alert_text(self):
        alert = WebDriverWait(self.driver, 5).until(
            expected_conditions.alert_is_present()
        )
        return alert.text

    def accept_alert(self):
        self.driver.switch_to.alert.accept()
