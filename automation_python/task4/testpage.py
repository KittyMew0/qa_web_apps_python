import logging
import yaml

from BaseApp import BasePage
from selenium.webdriver.common.by import By

class TestSeacrhLocators:
    ids = dict()
    with open("./locators.yaml") as f:
        locators = yaml.safe_load(f)
        
    for locator in locators["xpath"].keys():
        ids [locator] = (By.XPATH, locators["xpath"][locator]) 
        
    for locator in locators["css"].keys():
        ids [locator] = (By.CSS_SELECTOR, locators["css"][locator])


class OperationsHelper(BasePage):
    def enter_text_into_field(self, locator, word, description = None): 
        if description:
            element_name = description
        else:
            element_name = locator

        logging.debug(f"Send '{word}' to element {element_name}")
        field = self.find_element(locator)

        if not field:
            logging.error(f"Element {locator} not found")
            return False   
        try:
            field.clear()
            field.send_keys(word)
        except:
            logging.exception (f"Exception while operate with {locator}")
            return False
        return True

    def enter_login(self, word):
        logging.info(f"Send '{word}' to element {TestSeacrhLocators.LOCATOR_LOGIN_FIELD[1]}")
        login_field = self.find_element(TestSearchLocators.LOCATOR_LOGIN_FIELD)
        login_field.clear()
        login_field.send_keys(word)

    def enter_pass(self, word):
        pass_field = self.find_element(TestSearchLocators.LOCATOR_PASS_FIELD)
        pass_field.clear()
        pass_field.send_keys(word)

    def click_login_button(self):
        self.find_element(TestSearchLocators.LOCATOR_LOGIN_BTN).click()

    def get_error_text(self):
        error_field = self.find_element(TestSearchLocators.LOCATOR_ERROR_FIELD, time=2)
        return error_field.text

    def get_user_text(self):
        user_field = self.find_element(TestSearchLocators.LOCATOR_HELLO, time=2)
        return user_field.text

    def click_new_post_btn(self):
        self.find_element(TestSearchLocators.LOCATOR_NEW_POST_BTN).click()

    def enter_title(self, word):
        title_field = self.find_element(TestSearchLocators.LOCATOR_TITLE)
        title_field.clear()
        title_field.send_keys(word)

    def enter_description(self, word):
        desc_field = self.find_element(TestSearchLocators.LOCATOR_DESCRIPTION)
        desc_field.clear()
        desc_field.send_keys(word)

    def enter_content(self, word):
        content_field = self.find_element(TestSearchLocators.LOCATOR_CONTENT)
        content_field.clear()
        content_field.send_keys(word)

    def click_save_btn(self):
        self.find_element(TestSearchLocators.LOCATOR_SAVE_BTN).click()


    def click_contact_us_btn(self):
        self.find_element(TestSearchLocators.LOCATOR_CONTACT_US_BTN).click()

    def enter_your_name(self, word):
        name_field = self.find_element(TestSearchLocators.LOCATOR_YOUR_NAME_FIELD)
        name_field.clear()
        name_field.send_keys(word)

    def enter_your_email(self, word):
        email_field = self.find_element(TestSearchLocators.LOCATOR_YOUR_EMAIL_FIELD)
        email_field.clear()
        email_field.send_keys(word)

    def enter_contact_content(self, word):
        content_field = self.find_element(TestSearchLocators.LOCATOR_CONTENT_FIELD)
        content_field.clear()
        content_field.send_keys(word)

    def click_contact_us_submit_btn(self):
        self.find_element(TestSearchLocators.LOCATOR_CONTACT_US_SUBMIT_BTN).click()

    def get_alert_text(self):
        alert = self.driver.switch_to.alert
        return alert.text

    def enter_login(self, word):
        self.enter_text_into_field(TestSeacrhLocators.ids["LOCATOR_LOGIN_FIE LD"], word, description="login form")

    def get_alert(self):
        logging.info("Get alert text") 
        text = self.get_alert_text() 
        logging.info(text)
        return text
    
    def get_res_text(self):
        return self.get_text_from_element(TestSeacrhLocators.ids["LOCATOR_RES_LBL"]
        description = "result")

    def click_login_button(self):
        self.click_button(TestSeacrhLocators.ids["LOCATOR_LOGIN_BTN"], description="login")