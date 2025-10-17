import yaml
import logging
from BaseApp import BasePage
from selenium.webdriver.common.by import By

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='app.log'
)

with open("./locators.yaml") as f:
    locators = yaml.safe_load(f)

class TestSearchLocators:
    ids = dict()
    for locator in locators["xpath"].keys():
        ids[locator] = (By.XPATH, locators["xpath"][locator])
    for locator in locators["css"].keys():
        ids[locator] = (By.CSS_SELECTOR, locators["css"][locator])

class OperationsHelper(BasePage):
    def enter_text_into_field(self, locator_key, word, description=None):
        locator = TestSearchLocators.ids[locator_key]
        if description:
            element_name = description
        else:
            element_name = locator_key
        logging.info(f"Send '{word}' to element {element_name}")
        field = self.find_element(locator)
        if not field:
            logging.error(f"Element {locator_key} not found")
            return False
        try:
            field.clear()
            field.send_keys(word)
        except Exception as e:
            logging.exception(f"Exception while operating with {locator_key}: {e}")
            return False
        return True

    def click_button(self, locator_key, description=None):
        locator = TestSearchLocators.ids[locator_key]
        if description:
            element_name = description
        else:
            element_name = locator_key
        logging.info(f"Click button {element_name}")
        btn = self.find_element(locator)
        if not btn:
            logging.error(f"Button {locator_key} not found")
            return False
        try:
            btn.click()
        except Exception as e:
            logging.exception(f"Exception while clicking {locator_key}: {e}")
            return False
        return True

    def get_text_from_element(self, locator_key, description=None):
        locator = TestSearchLocators.ids[locator_key]
        if description:
            element_name = description
        else:
            element_name = locator_key
        logging.info(f"Get text from element {element_name}")
        element = self.find_element(locator)
        if not element:
            logging.error(f"Element {locator_key} not found")
            return None
        try:
            text = element.text
            logging.info(f"Text from {element_name}: {text}")
            return text
        except Exception as e:
            logging.exception(f"Exception while getting text from {locator_key}: {e}")
            return None

    def get_alert_text(self):
        logging.info("Get alert text")
        try:
            alert = self.driver.switch_to.alert
            text = alert.text
            logging.info(f"Alert text: {text}")
            return text
        except Exception as e:
            logging.exception(f"Exception with alert: {e}")
            return None

    # Удобные методы для тестов
    def enter_login(self, word):
        return self.enter_text_into_field("LOCATOR_LOGIN_FIELD", word, "login form")

    def enter_pass(self, word):
        return self.enter_text_into_field("LOCATOR_PASS_FIELD", word, "password form")

    def click_login_button(self):
        return self.click_button("LOCATOR_LOGIN_BTN", "login")

    def get_error_text(self):
        return self.get_text_from_element("LOCATOR_ERROR_FIELD", "error field")

    def get_user_text(self):
        return self.get_text_from_element("LOCATOR_HELLO", "user hello")

    def click_new_post_btn(self):
        return self.click_button("LOCATOR_NEW_POST_BTN", "new post")

    def enter_title(self, word):
        return self.enter_text_into_field("LOCATOR_TITLE", word, "title")

    def enter_description(self, word):
        return self.enter_text_into_field("LOCATOR_DESCRIPTION", word, "description")

    def enter_content(self, word):
        return self.enter_text_into_field("LOCATOR_CONTENT", word, "content")

    def click_save_btn(self):
        return self.click_button("LOCATOR_SAVE_BTN", "save")

    def click_contact_us_btn(self):
        return self.click_button("LOCATOR_CONTACT_US_BTN", "contact us")

    def enter_your_name(self, word):
        return self.enter_text_into_field("LOCATOR_YOUR_NAME_FIELD", word, "your name")

    def enter_your_email(self, word):
        return self.enter_text_into_field("LOCATOR_YOUR_EMAIL_FIELD", word, "your email")

    def enter_contact_content(self, word):
        return self.enter_text_into_field("LOCATOR_CONTENT_FIELD", word, "contact content")

    def click_contact_us_submit_btn(self):
        return self.click_button("LOCATOR_CONTACT_US_SUBMIT_BTN", "contact us submit")
