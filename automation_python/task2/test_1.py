## Условие: Добавить в наш тестовый проект шаг добавления поста после входа. Должна выполняться проверка на наличие названия поста на странице сразу после его создания.

## Совет: не забудьте добавить небольшие ожидания перед и после нажатия кнопки создания поста.

import yaml
import time
from module import Site

with open("./testdata.yaml") as f:
    testdata = yaml.safe_load(f)

site = Site(testdata["address"])

def test_step1(x_selector1, x_selector2, x_selector3, btn_selector, er1):
    input1 = site.find_element("xpath", x_selector1)
    input1.send_keys("test")
    input2 = site.find_element("xpath", x_selector2)
    input2.send_keys("test")
    btn = site.find_element("css", btn_selector)
    btn.click()
    err_label = site.find_element("xpath", x_selector3)
    text = err_label.text
    site.quit()
    assert text == er1

def test_create_post_and_check(
    x_selector1, x_selector2, btn_selector, er2,
    create_post_btn, post_title_input, post_description_input,
    post_content_input, post_save_btn, post_title_on_page, post_title
):


    input1 = site.find_element("xpath", x_selector1)
    input1.send_keys(testdata["name"])
    input2 = site.find_element("xpath", x_selector2)
    input2.send_keys(testdata["passwd"])
    btn = site.find_element("css", btn_selector)
    btn.click()

    hello_label = site.find_element("xpath", x_selector3)
    assert hello_label.text == er2, "Ошибка входа"

    create_btn = site.find_element("xpath", create_post_btn)
    create_btn.click()

    title_input = site.find_element("xpath", post_title_input)
    title_input.send_keys(post_title)

    description_input = site.find_element("xpath", post_description_input)
    description_input.send_keys("Тестовое описание")

    content_input = site.find_element("xpath", post_content_input)
    content_input.send_keys("Тестовое содержимое")

    time.sleep(testdata["sleep_time"])

    save_btn = site.find_element("xpath", post_save_btn)
    save_btn.click()

    time.sleep(testdata["wait"])

    title_on_page = site.find_element("xpath", post_title_on_page)
    assert title_on_page.text == post_title, "Заголовок поста не найден на странице"

    site.quit()
