import pytest
import yaml
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='app.log'
)

with open("./config.yaml") as f:
    testdata = yaml.safe_load(f)

@pytest.fixture(scope="session")
def browser():
    browser_name = testdata["browser"]
    logging.info(f"Starting browser: {browser_name}")
    if browser_name == "firefox":
        service = Service(executable_path=GeckoDriverManager().install())
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(service=service, options=options)
    else:
        service = Service(executable_path=ChromeDriverManager().install())
        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(service=service, options=options)
    yield driver
    logging.info("Closing browser")
    driver.quit()

@pytest.fixture()
def name():
    return testdata["name"]
