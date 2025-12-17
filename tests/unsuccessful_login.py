from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils import config


def test_unsuccessful_login(setup):
    driver=setup
    login=LoginPage(driver)
    login.enter_username(config.DUMMY_USER)
    login.enter_password(config.DUMMY_PASS)
    error_msg = driver.find_element("id", "errorMsg").text
    assert "incorrect" in error_msg.lower()







