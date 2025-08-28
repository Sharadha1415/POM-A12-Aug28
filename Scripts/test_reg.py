from POM.register import Register
from generic_utilities.excel_utility import excel_data

locators = excel_data('reg')
# print(locators)
## {'fname': 'Maanas', 'lname': 'Jadhav', 'email': 'maanas@gmail.com', 'pwd': 'maanas@12345', 'pwd_confirm': 'maanas@12345'}


def test_reg(browser_setup):
    r = Register(browser_setup)
    r.click_on_reg()
    r.click_on_gender_btn()
    r.enter_firstname(locators['fname'])
    r.enter_lastname(locators['lname'])
    r.enter_reg_email(locators['email'])
    r.enter_reg_pwd(locators['pwd'])
    r.enter_confirm_pwd(locators['pwd_confirm'])

