## task 1

import requests
import yaml

with open("config.yaml") as f:
    data = yaml.safe_load(f)

    # creating new post
    create_res = requests.post(
        data["address"] + "api/posts",
        headers = header,
        data = new_post_data
    )
    assert create_res.status_code == 200, f"Ошибка создания поста: {create_res.content}"

    # checking by description
    get_res = requests.get(
        data["address"] + "api/posts",
        headers = header
    )
    descriptions = [post["description"] for post in get_res.json()["data"]]
    assert new_post_data["description"] in descriptions, "Пост не найден по описанию"
