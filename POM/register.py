from object_repository.reg_repo import RegisterLocators
from generic_utilities.webdriver_utility import SeleniumWrapper

r_loc = RegisterLocators()

class Register:

    def __init__(self, driver):
        self.driver = driver
        self.sel = SeleniumWrapper(driver)

    def click_on_reg(self):
        self.sel.click_on_ele(r_loc.reg_link)

    def click_on_gender_btn(self):
        self.sel.click_on_ele(r_loc.gender_btn)

    def enter_firstname(self, fname):
        self.sel.enter_data(r_loc.firstname, fname)

    def enter_lastname(self, lname):
        self.sel.enter_data(r_loc.lastname, lname)

    def enter_reg_email(self, email):
        self.sel.enter_data(r_loc.reg_email, email)

    def enter_reg_pwd(self, pwd):
        self.sel.enter_data(r_loc.reg_pwd, pwd)

    def enter_confirm_pwd(self, confirm_pwd):
        self.sel.enter_data(r_loc.confirm_pwd, confirm_pwd)