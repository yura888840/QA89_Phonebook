from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from pages.base_page import BasePage

class ContactPage(BasePage):
    ADD_NAV_LINK = (By.CSS_SELECTOR, "[href='/add']")
    NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Name']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Last Name']")
    PHONE_INPUT = (By.CSS_SELECTOR,"input[placeholder='Phone']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[placeholder='Email']")
    ADDRESS_INPUT = (By.CSS_SELECTOR, "input[placeholder='Address']")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='description']")

    SAVE_BTN = (By.XPATH, "//button[b[text()='Save']]")

    def open_contact_form(self):
        self.click(self.ADD_NAV_LINK)

    def fill_name(self, name):
        self.fill(self.NAME_INPUT, name)

    def fill_last_name(self, lastname):
        self.fill(self.LAST_NAME_INPUT, lastname)

    def fill_phone(self, phone):
        self.fill(self.PHONE_INPUT, phone)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_address(self, address):
        self.fill(self.ADDRESS_INPUT, address)

    def fill_description(self, description):
        self.fill(self.DESCRIPTION_INPUT, description)

    def fill_contact_form(self, contact):
        self.fill_name(contact.first_name)
        self.fill_name(contact.last_name)
        self.fill_name(contact.phone_number)
        self.fill_name(contact.email)
        self.fill_name(contact.address)
        self.fill_name(contact.description)

    def submit_contact(self):
        self.click(self.SAVE_BTN)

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

    def create_contact(self, contact):
        self.open_contact_form()
        self.fill_contact_form(contact)
        self.submit_contact()

