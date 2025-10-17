import logging
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='app.log'
)

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://test-stand.gb.ru"

    def find_element(self, locator, time=10):
        try:
            element = WebDriverWait(self.driver, time).until(
                EC.presence_of_element_located(locator),
                message=f"Can't find element by locator {locator}"
            )
            logging.info(f"Element found: {locator}")
            return element
        except Exception as e:
            logging.exception(f"Exception while finding element: {e}")
            return None

    def get_element_property(self, locator, property):
        element = self.find_element(locator)
        if element:
            return element.value_of_css_property(property)
        else:
            logging.error(f"Property {property} not found in element with locator {locator}")
            return None

    def go_to_site(self):
        try:
            self.driver.get(self.base_url)
            logging.info("Opened site")
        except Exception as e:
            logging.exception(f"Exception while opening site: {e}")

    def get_alert_text(self):
        try:
            alert = self.driver.switch_to.alert
            text = alert.text
            logging.info(f"Alert text: {text}")
            return text
        except Exception as e:
            logging.exception(f"Exception with alert: {e}")
            return None
