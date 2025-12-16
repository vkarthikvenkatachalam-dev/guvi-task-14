from pages.login_page import LoginPage
from utils import config


def test_unsuccessful_login(driver):
    login = LoginPage(driver)
    login.enter_username(config.VALID_USER)
    login.enter_password(config.INVALID_PASSWORD)
    error_message = driver.find_element("id","incorrect password").text
    assert "incorrect password" in error_message.lower()
