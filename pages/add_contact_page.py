from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


class ContactPage:
    ADD_NAV_LINK = (By.CSS_SELECTOR, "[href='/add']")
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    PHONE_INPUT = (By.CSS_SELECTOR,"input[placeholder='Phone']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='Email']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='description']")

    SAVE_BTN = (By.XPATH, "//button[b[text()='']]")

    def __init__(self, driver):
        self.driver = driver

    def open_contact_form(self):
        self.driver.find_element(*self.ADD_NAV_LINK).click()

    def fill_name(self, name):
        self.driver.find_element(*self.NAME_INPUT).clear()
        self.driver.find_element(*self.NAME_INPUT).send_keys(name)

    def fill_last_name(self, lastname):
        self.driver.find_element(*self.LAST_NAME_INPUT).clear()
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(lastname)

    def fill_phone(self, phone):
        self.driver.find_element(*self.PHONE_INPUT).clear()
        self.driver.find_element(*self.PHONE_INPUT).send_keys(phone)

    def fill_email(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def fill_address(self, address):
            self.driver.find_element(*self.ADDRESS_INPUT).clear()
            self.driver.find_element(*self.ADDRESS_INPUT).send_keys(address)

    def fill_description(self, description):
        self.driver.find_element(*self.DESCRIPTION_INPUT).clear()
        self.driver.find_element(*self.DESCRIPTION_INPUT).send_keys(description)

    def fill_contact_form(self, contact):
        self.fill_name(contact.first_name)
        self.fill_name(contact.last_name)
        self.fill_name(contact.phone_number)
        self.fill_name(contact.email)
        self.fill_name(contact.address)
        self.fill_name(contact.description)

    def submit_contact(self):
        self.driver.find_element(*self.SAVE_BTN).click()

    def contact_card_visible(self, phone):
        locator = (By.XPATH, f"//h3[text()='{phone}']")
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_element_located(locator)
        )

        return element.is_displayed()

    def open_card_details(self, phone):
        card = self.driver.find_element(By.XPATH, f"//h3[text()='{phone}']/..")
        card.click()

        # locator = (By.XPATH, f"//h3[text()='{phone}']")
        # element = WebDriverWait(self.driver, 5).until(
        #     expected_conditions.presence_of_element_located(locator)
        # )
        #
        # return element.is_displayed()

