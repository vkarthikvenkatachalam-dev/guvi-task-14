import pytest
from selenium import webdriver
from utils import config


from selenium.webdriver.edge.options import Options
@pytest.fixture()
def setup():
     options = Options()
     options.add_argument("--start-maximized")
     driver=webdriver.Edge(options=options)
     driver.get(config.BASE_URL)
     #driver.maximize_window()
     yield driver
     driver.quit()

