from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):

    PROFILE_PIC=(By.XPATH,"//img[@src='https://zenimages.s3.ap-south-1.amazonaws.com/assets/profileimage4.png']")
    LOG_OUT_BUTTON=(By.XPATH,"//div[text()='Log out']")

    def logout(self):
        self.wait_and_click(self.PROFILE_PIC)
        self.wait_and_click(self.LOG_OUT_BUTTON)
