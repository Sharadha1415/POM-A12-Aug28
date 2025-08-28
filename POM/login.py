from object_repository.login_repo import LoginLocators
from generic_utilities.webdriver_utility import SeleniumWrapper

l_loc = LoginLocators()

class Login:

    def __init__(self, driver):
        self.driver = driver            ## self.driver --> driver
        self.sel = SeleniumWrapper(driver)

    def click_on_login(self):
        self.sel.click_on_ele(l_loc.login_link)

    def enter_login_email(self, email):
        self.sel.enter_data(l_loc.login_email, email)

    def enter_login_pwd(self, pwd):
        self.sel.enter_data(l_loc.login_pwd, pwd)

