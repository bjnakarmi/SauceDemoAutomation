from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as s
import pytest


@pytest.fixture
def browser():
    print('Setting up the browser ....')
    driver = webdriver.Chrome(service = s(ChromeDriverManager().install()))
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    print('Tearing down the browser ....')
    driver.quit()
