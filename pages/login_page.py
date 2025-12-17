import time

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    NAME =(By.XPATH, "//input[@placeholder='Enter your mail']")
    PASSWORD =(By.XPATH,"//input[@placeholder='Enter your password ']")
    SIGN_IN_BUTTON =(By.XPATH,"//button[@type='submit']")
    def enter_username(self,username):
        self.wait_and_send_keys(self.NAME,username)
    def enter_password(self,password):
        self.wait_and_send_keys(self.PASSWORD,password)
        self.wait_and_click(self.SIGN_IN_BUTTON)

    def login(self,valid_username,valid_password):
        self.enter_username(valid_username)
        self.enter_password(valid_password)

    def enter_name(self, username):
        self.slow_type(self.NAME, username)








