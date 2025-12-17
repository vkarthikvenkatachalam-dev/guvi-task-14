from selenium.common import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class HomePage(BasePage):

    PROFILE_PIC=(By.XPATH,"//img[@src='https://zenimages.s3.ap-south-1.amazonaws.com/assets/profileimage4.png']")
    LOG_OUT_BUTTON=(By.XPATH,"//div[text()='Log out']")

    def logout(self):
        self.wait_and_click(self.PROFILE_PIC)
        self.wait_and_click(self.LOG_OUT_BUTTON)


    def close_popup(self):
        try:
           close=self.wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='mobile-app-promotion-main-div']/descendant::*[contains(@class,'close')]")))
           close.click()
        except TimeoutException:
            print("Popup not displayed")


