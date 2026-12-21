from selenium.webdriver.common.by import By

from NSW.environments import URLs
from NSW.utilities.web_ui.base_page import BasePage


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    __reg_title = (By.CSS_SELECTOR, 'h1.reg__subtitle')
    __reg_description = (By.CSS_SELECTOR, 'p.reg__subtext > span')
    __email_field_name = (By.CSS_SELECTOR, 'span.NS-label-title')
    __email_field = (By.XPATH, '//span[contains(@class, "NS-label__input-email")]')
    __email_field_input = (__email_field[0], __email_field[1] + '/input')
    __reset_button = (By.XPATH, '//form//button[@class="NS-button NS-button__greenblue"]')
    __error_message = (By.CSS_SELECTOR, 'span.NS-label__input--errormessage')
    __error_triangle = (By.XPATH, '//i[contains(@class, "fa-exclamation-triangle")][@style=""]')
    __login_button_title = (By.CSS_SELECTOR, '.reg__text--middle > span')
    __login_button = (By.CSS_SELECTOR, '.reg__text--middle > a')
    __login_button_name = (By.CSS_SELECTOR, '.reg__text--middle > a > span')
    __login_button_in_header = (By.CSS_SELECTOR, 'div.vueTip-item-wrap')

    def wait_until_url_not_to_be_forgot_password(self):
        self._wait_until_url_not_to_be(URLs.FORGOT_PASSWORD_PAGE_URL)

    def press_login_link(self):
        self._click(self.__login_button)

    def press_reset_button(self):
        self._click(self.__reset_button)

    def get_reg_title(self):
        return self._get_text(self.__reg_title)

    def get_reg_description(self):
        return self._get_text(self.__reg_description)

    def get_email_field_name(self):
        return self._get_text(self.__email_field_name)

    def get_email_field_placeholder(self):
        return self._get_attribute(attribute='placeholder', locator=self.__email_field_input)

    def get_reset_button_name(self):
        return self._get_text(self.__reset_button)

    def get_login_button_title(self):
        return self._get_text(self.__login_button_title)

    def get_login_button_name(self):
        return self._get_text(self.__login_button_name)

    def get_email_from_email_field(self):
        return self._get_text_from_field(self.__email_field_input)

    def get_error_message(self):
        return self._get_text(self.__error_message)

    def input_email(self, value):
        self._send_keys(locator=self.__email_field_input, value=value, is_clear=True)
        return self

    def is_error_triangle_present(self):
        return self._is_element_visible(self.__error_triangle)

    def is_red_highlighting_present(self):
        asc = (self.__email_field[0], self.__email_field[1] + '[contains(@class, "error")]')
        return self._is_element_visible(asc)

    def is_login_button_present(self):
        return self._is_element_visible(self.__login_button)

    def is_user_logged_out(self):
        return self._is_element_visible(self.__login_button_in_header)

    def is_url_to_be_resetting_send_email(self):
        return True if self._wait_until_url_to_be(URLs.RESETTING_SEND_EMAIL_PAGE_URL) else False
