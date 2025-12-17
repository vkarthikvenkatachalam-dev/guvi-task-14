from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils import config


def test_successful_login(setup):
    driver = setup
    successful_login = LoginPage(driver)
    home = HomePage(driver)
    successful_login.login(config.VALID_USER,config.VALID_PASS)
    assert home.wait_for_element(home.PROFILE_PIC)

