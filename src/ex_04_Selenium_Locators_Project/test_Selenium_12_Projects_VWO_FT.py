import time

import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


@allure.title("Positive Testcase - App.vwo.com Singup Button Verification.")
@allure.description("Verify that FREE Trail button is clicked, Navigated to next page")
def test_negative_vwo_free_trail_project3():
    driver = webdriver.Chrome()
    driver.get("https://app.vwo.com/#/login")

    # <a
    # href="https://vwo.com/free-trial/?utm_medium=website&amp;utm_source=login-page&amp;utm_campaign=mof_eg_loginpage"
    # class="text-link Td(n)"
    # data-qa="bericafeqo"
    # vwo-html-translate="login:startFreeTrial">Start a free trial
    # </a>

    # Link Text and PARTIAL Text Concept

    # LINK_TEXT == Full Excat match

    #anchor_tag_element = driver.find_element(By.LINK_TEXT, "Start a free trial")
    #anchor_tag_element.click()

    # PARTIAL_LINK_TEXT = contains
    anchor_tag_element = driver.find_element(By.PARTIAL_LINK_TEXT, "Start")
    anchor_tag_element.click()

    assert driver.current_url == "https://vwo.com/free-trial/?utm_medium=website&utm_source=login-page&utm_campaign=mof_eg_loginpage"

    all_links_page = driver.find_elements(By.TAG_NAME,  "a")
    print(len(all_links_page))
    for i in all_links_page:
        print(i.text)

    driver.quit()