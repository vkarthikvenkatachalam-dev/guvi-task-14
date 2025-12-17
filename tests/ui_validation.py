import time
from logging import exception

from pages.login_page import LoginPage
from utils import config


def test_username_input_visible(setup):
    login = LoginPage(setup)
    login.enter_username(config.VALID_USER)
    assert login.wait_for_element(login.NAME)



def test_password_input_visible(setup):
    login=LoginPage(setup)
    login.enter_username("dummy")
    assert login.wait_for_element(login.PASSWORD)

