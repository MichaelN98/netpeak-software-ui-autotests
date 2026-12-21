from NSW.page_objects.forgot_password_page import ForgotPasswordPage
from NSW.page_objects.google_login_page import GoogleLoginPage
from NSW.page_objects.popup_login import PopUpLogin
from NSW.page_objects.ucp_licenses import UcpLicenses
from NSW.page_objects.ucp_subscriptions import UcpSubscription
from NSW.utilities.web_ui.base_page import BasePage

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckerPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(self.driver, 10, 5)

    __log_in_header = (By.XPATH, "//a[@class='auth_button']")

    def click_login_in_header(self):
        self._click(self.__log_in_header)
        return PopUpLogin(self.driver)
