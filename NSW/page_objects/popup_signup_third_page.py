from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from NSW.environments import URLs
from NSW.page_objects.popup_signup_second_page import PopUpSignUpSecondPage


class PopUpSignUpThirdPage(PopUpSignUpSecondPage):
    def __init__(self, driver):
        super().__init__(driver)

    __password_field_name = (By.CSS_SELECTOR, '#passwordInput > * > span.NS-label-title')
    __generate_password_button = (By.CSS_SELECTOR, '#btnGenerate')
    __password_field = (By.XPATH, 'div.NS-modal__auth >* label:nth-of-type(1) > span.NS-label__input--wrap')
    __password_field_input = (By.CSS_SELECTOR, __password_field[1] + ' > input')
    __password_field_lock = (By.CSS_SELECTOR, __password_field[1] + ' > i.fa-lock')
    __password_field_show_pass_btn = (By.CSS_SELECTOR, __password_field[1] + ' > .NS-label__input--showPasswd')
    __password_field_show_pass_eye_disabled = (By.CSS_SELECTOR, __password_field_show_pass_btn[1] + ' > i.fa-eye-slash')
    __password_field_show_pass_eye_enabled = (By.CSS_SELECTOR, __password_field_show_pass_btn[1] + ' > i.fa-eye')
    __password_field_filled_successfully = (By.CSS_SELECTOR, 'label:nth-of-type(1) > span.successfully')
    __password_field_filled_wrong = (By.CSS_SELECTOR, 'label:nth-of-type(1) > span.error')
    __password_field_error_message = (By.CSS_SELECTOR, 'label:nth-of-type(1) > .NS-label__input--errormessage')

    __confirm_password_field_name = (By.CSS_SELECTOR, '.NS-label:not(#passwordInput) > .NS-label__group > '
                                                      '.NS-label-title')
    __confirm_password_field = (By.CSS_SELECTOR, 'label:nth-of-type(2) > span.NS-label__input--wrap')
    __confirm_password_field_input = (By.CSS_SELECTOR, __confirm_password_field[1] + ' > input')
    __confirm_password_field_lock = (By.CSS_SELECTOR, __confirm_password_field[1] + ' > i.fa-lock')
    __confirm_password_field_show_pass_btn = (By.CSS_SELECTOR, __confirm_password_field[1] +
                                              ' > .NS-label__input--showPasswd')
    __confirm_password_field_show_pass_eye_disabled = (By.CSS_SELECTOR, __confirm_password_field_show_pass_btn[1] +
                                              ' > i.fa-eye-slash')
    __confirm_password_field_show_pass_eye_enabled = (By.CSS_SELECTOR, __confirm_password_field_show_pass_btn[1] +
                                                      ' > i.fa-eye')
    __confirm_password_field_filled_successfully = (By.CSS_SELECTOR, 'label:nth-of-type(2) > span.successfully')
    __confirm_password_field_filled_wrong = (By.CSS_SELECTOR, 'label:nth-of-type(2) > span.error')
    __confirm_password_field_error_message = (By.CSS_SELECTOR, 'label:nth-of-type(2) > .NS-label__input--errormessage')

    __finish_button = (By.CSS_SELECTOR, 'button#passwordBtnNext')
    __finish_button_name = (By.CSS_SELECTOR, __finish_button[1] + ' > span:nth-of-type(1)')

    __download_description = (By.CSS_SELECTOR, 'div.NS-modal__auth__download_description')
    __back_button = (By.CSS_SELECTOR, 'div.NS-modal__auth__backLink--password')

    def press_generate_password(self):
        self._click(self.__generate_password_button)

    def press_back_button(self):
        self._click(self.__back_button)
        self._wait_until_url_not_to_be(URLs.SIGNUP_THIRD_PAGE_POPUP_URL)

    def press_show_password_btn(self):
        self._click(self.__password_field_show_pass_btn)
        return self

    def press_show_confirmed_password_btn(self):
        self._click(self.__confirm_password_field_show_pass_btn)
        return self

    def press_finish_button(self):
        self._click(self.__finish_button)

    def press_escape_button(self):
        self._send_keys(locator=self.__finish_button, value=Keys.ESCAPE, is_clear=False)
        self._wait_until_url_not_to_be(URLs.SIGNUP_THIRD_PAGE_POPUP_URL)
        return self

    def press_back_browser_button(self, url):
        self._back()
        self._wait_until_url_not_to_be(url)
        return self

    def input_password(self, value):
        self._send_keys(locator=self.__password_field_input, value=value)
        return self

    def input_confirmed_password(self, value):
        self._send_keys(locator=self.__confirm_password_field_input, value=value)
        return self

    def clear_password_field(self):
        self._click(self.__password_field_input)
        self._send_keys(locator=self.__password_field_input,
                        value=(Keys.END, Keys.BACK_SPACE * len(self._get_attribute(locator=self.__password_field_input,
                                                                                   attribute='value'))), is_clear=False)
        return self

    def clear_confirm_password_field(self):
        self._click(self.__confirm_password_field_input)
        self._send_keys(locator=self.__confirm_password_field_input, value=(Keys.END, Keys.BACK_SPACE *
                        len(self._get_attribute(locator=self.__confirm_password_field_input,
                                                attribute='value'))), is_clear=False)
        return self

    def get_back_button_name(self):
        return self._get_text(self.__back_button)

    def get_password_field_name(self):
        return self._get_text(self.__password_field_name)

    def get_generate_password_button_name(self):
        return self._get_text(self.__generate_password_button)

    def get_password_field_placeholder(self):
        return self._get_attribute(locator=self.__password_field_input, attribute='placeholder')

    def get_confirm_password_field_name(self):
        return self._get_text(self.__confirm_password_field_name)

    def get_confirm_password_field_placeholder(self):
        return self._get_attribute(locator=self.__confirm_password_field_input, attribute='placeholder')

    def get_finish_button_name(self):
        return self._get_text(self.__finish_button_name)

    def get_download_description(self):
        return self._get_text(self.__download_description)

    def get_password(self):
        return self._get_text_from_field(self.__password_field_input)

    def get_confirmed_password(self):
        return self._get_text_from_field(self.__confirm_password_field_input)

    def get_password_field_error_message(self):
        return self._get_text(self.__password_field_error_message)

    def get_confirm_password_field_error_message(self):
        return self._get_text(self.__confirm_password_field_error_message)

    def is_password_field_lock_present(self):
        return self._is_element_visible(self.__password_field_lock)

    def is_confirm_password_field_lock_present(self):
        return self._is_element_visible(self.__confirm_password_field_lock)

    def is_finish_button_enabled(self):
        return self._is_enabled(self.__finish_button)

    def is_password_field_successfully_filled(self):
        return self._is_element_visible(self.__password_field_filled_successfully)

    def is_password_field_wrong_filled(self):
        return self._is_element_visible(self.__password_field_filled_wrong)

    def is_confirm_password_field_successfully_filled(self):
        return self._is_element_visible(self.__confirm_password_field_filled_successfully)

    def is_confirm_password_field_wrong_filled(self):
        return self._is_element_visible(self.__confirm_password_field_filled_wrong)

    def is_show_pass_eye_disabled_present(self):
        return self._is_element_visible(self.__password_field_show_pass_eye_disabled)

    def is_show_pass_eye_enabled_present(self):
        return self._is_element_visible(self.__password_field_show_pass_eye_enabled)

    def is_show_confirmed_pass_eye_disabled_present(self):
        return self._is_element_visible(self.__confirm_password_field_show_pass_eye_disabled)

    def is_show_confirmed_pass_eye_enabled_present(self):
        return self._is_element_visible(self.__confirm_password_field_show_pass_eye_enabled)

