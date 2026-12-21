import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from NSW.utilities.web_ui.base_page import BasePage


class GmailPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    __email_input = (By.XPATH, '//input[@type="email"]')
    __password_input = (By.XPATH, '//input[@type="password"]')
    __mail = (By.XPATH, '//div[@class="UI"]//tbody/tr[{}]')
    __mail_subject = (By.XPATH, __mail[1] + '/td[5]/div/div/div/span')
    __verification_code = (By.XPATH, '//tbody//b')

    def input_email(self, email):
        self._send_keys(locator=self.__email_input, value=email)
        return self

    def input_password(self, password):
        self._send_keys(locator=self.__password_input, value=password)
        return self

    def submit_email(self):
        self._send_keys(locator=self.__email_input, value=Keys.ENTER)

    def submit_password(self):
        self._send_keys(locator=self.__password_input, value=Keys.ENTER)

    def get_email_verification_code(self):
        correct_mail_subject = 'Your verification code'
        verification_code = ''
        timeout = 60
        while timeout > 0:
            mail_subject = self._get_text(self.__mail_subject)
            if mail_subject == correct_mail_subject:
                self._click(self.__mail)
                verification_code = self._get_text(self.__verification_code)
                continue
            else:
                time.sleep(1)
                timeout -= 1
        return verification_code

    def get_mail_time(self):
        pass

    def get_current_time(self):
        return self._get_current_datetime('%H.%M')