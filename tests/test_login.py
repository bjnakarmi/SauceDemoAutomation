import pytest
from pages.login_page import LoginPage
from utils.config import CONFIG

@pytest.mark.parametrize('username, password', [(CONFIG['login-username'], CONFIG['login-password'])])
def test_login(browser, username, password):
    browser.get('https://www.saucedemo.com')
    login_page = LoginPage(browser)
    login_page.set_username(username)
    login_page.set_password(password)
    login_page.click_login()
    print(browser.title)
    assert browser.title == 'Swag Labs'
