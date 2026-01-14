## // Locators - Find the Web elements
#Open the URL https://www.idrive360.com/enterprise/login
# Find the Email id** and enter the email as augtest_040823@idrive.com
# Find the Pass inputbox** and enter 123456 .
# Find and Click on the sign in button
# Verify that the error message is shown "_**Your email, password, IP address or location did not match"**_


import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def test_project_2_idrive360_positive():
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    driver = webdriver.Chrome(chrome_options)
    driver.get("https://www.idrive360.com/enterprise/login")
    time.sleep(5)

    # <input _ngcontent-oxk-c171=""
    # type="email"
    # id="username"
    # name="username"
    # autofocus=""
    # class="id-form-ctrl ng-pristine ng-valid ng-touched">

    user_name_input_box = driver.find_element(By.NAME, "username")
    user_name_input_box.send_keys("augtest_040823@idrive.com")


    # <input _ngcontent-syx-c171=""
    # id="password"
    # name="password"
    # tabindex="0"
    # maxlength="20"
    # class="id-form-ctrl ng-untouched ng-pristine ng-valid"
    # type="password">

    pasword_input_box = driver.find_element(By.ID, "password")
    pasword_input_box.send_keys("123456")

    # <button _ngcontent-syx-c171=""
    # type="submit"
    # id="frm-btn"
    # class="id-btn id-info-btn-frm">Sign in</button>

    button_signup = driver.find_element(By.ID, "frm-btn")
    button_signup.click()
    time.sleep(20)

    # <button _ngcontent-yvu-c154=""
    # class="id-btn id-warning-btn-drk id-tkn-btn"
    # style="display: block;">Upgrade Now!</button>

    button_update = driver.find_element(By.CLASS_NAME, "id-warning-btn")
    button_update.click()
    assert "Upgrade Now!" == button_update.text
    time.sleep(5)

    # <h5 _ngcontent-yvu-c141=""
    # class="id-card-title">Your free trial has expired!</h5>

    update_message_box = driver.find_element(By.CLASS_NAME, "id-card-title")
    update_message_box.send_keys("Your free trial has expired!")
    assert "Your free trial has expired!" == update_message_box.text
    time.sleep(10)

    driver.quit()