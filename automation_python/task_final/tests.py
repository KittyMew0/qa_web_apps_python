import yaml
import time
import logging
import pytest
from testpage import OperationsHelper

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='app.log'
)

with open("./config.yaml") as f:
    testdata = yaml.safe_load(f)

@pytest.fixture()
def name():
    return testdata["name"]

@pytest.fixture()
def passwd():
    return testdata["passwd"]

def test_step1(browser):
    logging.info("Test 1 Start: Check login with incorrect credentials")
    testpage = OperationsHelper(browser)
    testpage.go_to_site()
    testpage.enter_login("test")
    testpage.enter_pass("test")
    testpage.click_login_button()
    assert testpage.get_error_text() == "401"

def test_step2(browser, name, passwd):
    logging.info("Test 2 Start: Check successful login")
    testpage = OperationsHelper(browser)
    testpage.go_to_site()
    testpage.enter_login(name)
    testpage.enter_pass(passwd)
    testpage.click_login_button()
    assert testpage.get_user_text() == f"Hello, {name}"

def test_step3(browser, name, passwd):
    logging.info("Test 3 Start: Create new post and check its title")
    testpage = OperationsHelper(browser)
    testpage.go_to_site()
    testpage.enter_login(name)
    testpage.enter_pass(passwd)
    testpage.click_login_button()
    testpage.click_new_post_btn()
    testpage.enter_title("testtitle")
    testpage.enter_content("testcontent")
    testpage.enter_description("testdesc")
    time.sleep(testdata["sleep_time"])
    testpage.click_save_btn()
    time.sleep(testdata["wait"])
    assert testpage.get_text_from_element("LOCATOR_TITLE", "post title") == "testtitle"

def test_contact_us_form(browser, name, passwd):
    logging.info("Test 4 Start: Fill and submit contact us form")
    testpage = OperationsHelper(browser)
    testpage.go_to_site()
    testpage.enter_login(name)
    testpage.enter_pass(passwd)
    testpage.click_login_button()
    testpage.click_contact_us_btn()
    testpage.enter_your_name("Test Name")
    testpage.enter_your_email("test@example.com")
    testpage.enter_contact_content("Test content")
    testpage.click_contact_us_submit_btn()
    alert_text = testpage.get_alert_text()
    assert "Form submitted" in alert_text
