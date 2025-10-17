from BaseApp import BasePage
from selenium.webdriver.common.by import By

class TestSearchLocators:
    LOCATOR_LOGIN_FIELD = (By.XPATH, """//*[@id="login"]/div[1]/label/input""")
    LOCATOR_PASS_FIELD = (By.XPATH, """//*[@id="login"]/div[2]/label/input""")
    LOCATOR_LOGIN_BTN = (By.CSS_SELECTOR, "button")
    LOCATOR_ERROR_FIELD = (By.XPATH, """//*[@id="app"]/main/div/div/div[2]/h2""")
    LOCATOR_HELLO = (By.XPATH, """//*[@id="app"]/main/nav/ul/li[3]/a""")
    LOCATOR_NEW_POST_BTN = (By.XPATH, """//*[@id="create-btn"]""")
    LOCATOR_TITLE = (By.XPATH, """//*[@id="create-item"]/div[1]/div/label/input""")
    LOCATOR_DESCRIPTION = (By.XPATH, """//*[@id="create-item"]/div[2]/div/label/textarea""")
    LOCATOR_CONTENT = (By.XPATH, """//*[@id="create-item"]/div[3]/div/label/textarea""")
    LOCATOR_SAVE_BTN = (By.XPATH, """//*[@id="create-item"]/div[4]/button[2]""")

    LOCATOR_CONTACT_US_BTN = (By.XPATH, """//*[@id="app"]/main/nav/ul/li[2]/a""")
    LOCATOR_YOUR_NAME_FIELD = (By.XPATH, """//*[@id="contact"]/div[1]/label/input""")
    LOCATOR_YOUR_EMAIL_FIELD = (By.XPATH, """//*[@id="contact"]/div[2]/label/input""")
    LOCATOR_CONTENT_FIELD = (By.XPATH, """//*[@id="contact"]/div[3]/label/textarea""")
    LOCATOR_CONTACT_US_SUBMIT_BTN = (By.XPATH, """//*[@id="contact"]/div[4]/button""")

class OperationsHelper(BasePage):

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
