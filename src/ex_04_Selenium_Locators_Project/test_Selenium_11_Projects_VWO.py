import time

import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


@allure.title("Negative Testcase - App.vwo.com - Wrong Email, Pass -> Error Message")
@allure.description("Verify that if email/pass is wrong, we will get a message")
def test_verify_login_app_vwo():
    driver = webdriver.Chrome()
    driver.get("https://app.vwo.com/#/login")

    # option 1 is basically interact with the input box and enter a random username and password.
    # we need to click this submit button
    # After waiting for some time, we need to verify the error message.

    # <input
    # type="email"
    # class="text-input W(100%)"
    # name="username"
    # vwo-html-translate-attr="placeholder"
    # vwo-html-translate-placeholder="login:enterEmailID"
    # id="login-username"
    # data-qa="hocewoqisi"
    # placeholder="Enter email ID"
    # >

    email_web_element = driver.find_element(By.ID, "login-username")
    email_web_element.send_keys("wrong@gmail.com")