from selenium.webdriver.support.wait import WebDriverWait

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils import config



def test_logout(setup):
    driver=setup
    login=LoginPage(driver)
    home=HomePage(driver)
    login.login(config.VALID_USER,config.VALID_PASS)
    print("login successful")
    home.close_popup()
    home.logout()
    print("logout successful")

