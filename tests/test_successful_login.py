from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils import config


def test_successful_login(setup):
    driver = setup
    login = LoginPage(driver)
    home = HomePage(driver)

    login.login(config.VALID_USER,config.VALID_PASSWORD)
    assert home.wait_for_element(home.PROFILE_PIC)

