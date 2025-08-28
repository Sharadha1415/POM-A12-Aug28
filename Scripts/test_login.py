from POM.login import Login
from generic_utilities.excel_utility import excel_data

locators = excel_data('login')
# print(locators)     ## {'email': 'maanas@gmail.com', 'pwd': 'maanas@12345'}

def test_login(browser_setup):
    l = Login(browser_setup)
    l.click_on_login()
    l.enter_login_email(locators['email'])
    l.enter_login_pwd(locators['pwd'])


