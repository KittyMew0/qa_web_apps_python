import pytest
import yaml 

with open ("./testdata.yaml") as f:
    testdata = yaml.safe_load(f)
name = testdata["name"]

@pytest.fixture()
def x_selector1():
    return """//*[@id="login"]/div[1]/label/input"""

@pytest.fixture()
def x_selector2():
    return """//*[@id="login"]/div[2]/lavel/input"""

@pytest.fixture()
def x_selector3():
    return """//*[@id="app"]/main/div/div/div[2]/h2"""

@pytest.fixture()
def x_selector4():
    return """//*[@id="app"]/main/nav/ul/li[3]/a"""

@pytest.fixture()
def btn_selector():
    return """button"""

@pytest.fixture()
def er1():
    return "401"

@pytest.fixture()
def er2():
    return "Hello, {}".format(name)

@pytest.fixture()
def create_post_btn():
    return testdata["create_post_btn"]

@pytest.fixture()
def post_title_input():
    return testdata["post_title_input"]

@pytest.fixture()
def post_description_input():
    return testdata["post_description_input"]

@pytest.fixture()
def post_content_input():
    return testdata["post_content_input"]

@pytest.fixture()
def post_save_btn():
    return testdata["post_save_btn"]

@pytest.fixture()
def post_title_on_page():
    return testdata["post_title_on_page"]

@pytest.fixture()
def post_title():
    return "Тестовый заголовок поста"