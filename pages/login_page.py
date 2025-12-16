import time

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    time.sleep(2)
    USER_NAME =(By.ID,":r1:")
    USER_PASSWORD =(By.ID,":r2:")
    SIGN_IN_BUTTON =(By.XPATH,"//button[@type='submit']")
    def enter_username(self,username):
        self.wait_and_send_keys(self.USER_NAME,username)
    def enter_password(self,password):
        self.wait_and_send_keys(self.USER_PASSWORD,password)
        self.wait_and_click(self.SIGN_IN_BUTTON)
    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)




