import time
import pytest

from selenium import webdriver

@pytest.fixture()
def browser_setup():
    driver = webdriver.Chrome()
    driver.get('https://demowebshop.tricentis.com/')
    time.sleep(2)
    yield driver
    driver.close()

## browser_setup --> driver


