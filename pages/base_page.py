import time

import pytest
from selenium.common import ElementClickInterceptedException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (TimeoutException, NoSuchElementException, ElementClickInterceptedException,
                                        NoAlertPresentException)


class BasePage:
    def __init__(self,driver,timeout=15):
        self.driver=driver
        self.wait=WebDriverWait(driver,timeout)
    def wait_and_click(self,locator):
        try:
            element=self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            print("element got clicked")

        except(TimeoutException,ElementClickInterceptedException):
            pytest.fail("element click failed")

    def wait_and_send_keys(self,locator,text):
        try:
            element=self.wait.until(EC.presence_of_element_located(locator))
            element.clear()
            element.send_keys(text)
            print("element got input")
        except TimeoutException:
            pytest.fail("unable to give input")
    def wait_for_element(self,locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            pytest.fail(f"element not visible:{locator}")



    def slow_type(self, locator, text, delay=0.2):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        for char in text:
            element.send_keys(char)
            time.sleep(delay)

    def handle_alert(self):
        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except NoAlertPresentException:
            pass









