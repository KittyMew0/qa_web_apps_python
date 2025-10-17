import pytest
import yaml
import requests

with open("config.yaml") as f:
    data = yaml.safe_load(f)

@pytest.fixture()
def login():
    res1 = requests.post(
        data["address"] + "gateway/login",
        data={"username": data["name"], "password": data["passwd"]}
    )
    return res1.json()["token"]

@pytest.fixture()
def testtext1():
    return "test"

@pytest.fixture()
def new_post_data():
    return {
        "title": "Новый пост для теста",
        "description": "Уникальное описание для проверки",
        "content": "Содержимое нового поста"
    }
