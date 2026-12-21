from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from NSW.environments import URLs
from NSW.page_objects.forgot_password_page import ForgotPasswordPage
from NSW.page_objects.ucp_licenses import UcpLicenses
from NSW.utilities.web_ui.base_page import BasePage


class PopUpLogin(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    __login_popup_title = (By.XPATH, "//h1[@class='NS-modal__auth__title']")

    __google_login_button = (By.XPATH, "//a[@id='googleButton']")
    __second_google_page_header = (By.XPATH, "//div[@class='Bw8v1']")
    __email_input_gg = (By.XPATH, "//input[@type='email']")
    __password_input_gg = (By.XPATH, "//input[@type='password']")
    __login_button_in_google = (By.XPATH, "//div[@id='identifierNext']//button")

    __facebook_login_button = (By.XPATH, "//a[@id='facebookButton']")
    __second_facebook_page_header = (By.XPATH, "//div[@class='_4-u2 _1w1t _4-u8 _52jv']")
    __login_button_in_facebook = (By.XPATH, "//button[@id='loginbutton']")

    __separator_login = (By.XPATH, "//span[@class='reg__subtext']")

    __email_field_title = (By.XPATH, "//form//span[contains(@class, 'NS-label__input-email')]/"
                                     "ancestor::label//span[@class='NS-label-title']")
    __email_input = (By.XPATH, "//input[@name='email']")
    __email_field_red = (By.XPATH, "//span[contains(@class, 'NS-label__input-email error')]")
    __email_error_triangle = (By.XPATH, "//i[contains(@class,'fa-exclamation-triangle')][@style='']")

    __password_field_title = (By.XPATH, "//form//span[contains(@class, 'NS-label__input-passwd')]/"
                                        "ancestor::label//span[@class='NS-label-title']")
    __password_input = (By.XPATH, "//input[@type='password']")
    __password_field_red = (By.XPATH, "//span[contains(@class, 'NS-label__input-passwd error')]")

    __eye = (By.XPATH, "//i[contains(@class,'fa-eye')]")
    __slashed_eye = (By.XPATH, "//i[@class='fa fa-eye-slash']")
    __unslashed_eye = (By.XPATH, "//i[@class='fa fa-eye']")
    __shown_inputed_password = (By.XPATH, "//input[@type='text']")
    __hided_inputed_password = (By.XPATH, "//input[@type='password']")

    __error_message = (By.XPATH, "//span[contains(@class,'NS-label__input-passwd')]/"
                                 "ancestor::label//span[@class='NS-label__input--errormessage']")

    __forgot_password_button = (By.XPATH, "//span[contains(@class,'reg__info')]//span")
    __create_account_button = (By.XPATH, "//span[@class='login__regLink__item']")

    __login_button = (By.XPATH, "//button[@class='NS-button NS-button__greenblue reg__next']")
    __login_newNS_text = (By.XPATH, "//div[@class='login__regLink']/span[1]")

    __logged_header = (By.XPATH, "//a[@data-id='header-menu']")
    __title_of_cards_pricing = (By.XPATH, "//div[@id='periods_card_title']")
    __title_main_page = (By.XPATH, "//div[@class='home-page__head__img home-page__head__img--bg']")
    __title_spider_page = (By.XPATH, "//img[@alt='Netpeak Spider Logo']")
    __title_checker_page = (By.XPATH, "//img[@alt='Netpeak Checker Logo']")

    __cross_button = (By.CSS_SELECTOR, 'span.NS-modal__close')

    def set_email(self, email: str):
        self._send_keys(locator=self.__email_input, value=email)
        return self

    def set_password(self, password: str):
        self._send_keys(locator=self.__password_input, value=password)
        return self

    def set_email_gg(self, email: str):
        self._send_keys(locator=self.__email_input_gg, value=email)
        return self

    def set_password_gg(self, password: str):
        self._send_keys(locator=self.__password_input_gg, value=password)
        return self

    def force_input(self, value):
        self._force_send_keys(value)
        return self

    def click_login_button(self):
        self._click(self.__login_button)
        return self

    def click_login_button_to_go_to_stripe(self):
        self._click(self.__login_button)
        from NSW.page_objects.stripe import Stripe
        return Stripe(self.driver)

    def click_login_button_google(self):
        self._click(self.__google_login_button)
        return self

    def click_login_button_facebook(self):
        self._click(self.__facebook_login_button)
        return self

    def click_forgot_password_button(self):
        self._click(self.__forgot_password_button)
        return ForgotPasswordPage(self.driver)

    def click_create_account_button(self):
        self._click(self.__create_account_button)
        self._wait_until_url_not_to_be(URLs.LOGIN_URL)
        return BasePage(self.driver)

    def click_eye(self):
        self._click(self.__eye)
        return self

    def click_login_button_facebook_in_fb(self):
        self._click(self.__login_button_in_facebook)
        return UcpLicenses(self.driver)

    def click_login_button_google_in_gg(self):
        self._click(self.__login_button_in_google)
        return self

    def press_on_the_cross(self):
        self._click(self.__cross_button)
        self._wait_until_url_not_to_be(URLs.SIGNUP_FIRST_PAGE_POPUP_URL)
        return self

    def press_escape_button(self):
        self._send_keys(locator=self.__login_button, value=Keys.ESCAPE, is_clear=False)
        self._wait_until_url_not_to_be(URLs.SIGNUP_FIRST_PAGE_POPUP_URL)
        return self

    def get_login_h1_text(self):
        return self._get_text(self.__login_popup_title)

    def get_text_button_google_login(self):
        return self._get_text(self.__google_login_button)

    def get_text_button_facebook_login(self):
        return self._get_text(self.__facebook_login_button)

    def get_text_separator_login(self):
        return self._get_text(self.__separator_login)

    def get_text_placeholder_email_login(self):
        return self._get_attribute(locator=self.__email_input, attribute='placeholder')

    def get_text_placeholder_password_login(self):
        return self._get_attribute(locator=self.__password_input, attribute='placeholder')

    def get_login_title_email(self):
        return self._get_text(self.__email_field_title)

    def get_login_title_password(self):
        return self._get_text(self.__password_field_title)

    def get_text_forgotpassword(self):
        return self._get_text(self.__forgot_password_button)

    def get_text_login_button(self):
        return self._get_text(self.__login_button)

    def get_text_createacc(self):
        return self._get_text(self.__create_account_button)

    def get_text_newns(self):
        return self._get_text(self.__login_newNS_text)

    def get_inputed_value_from_email_field(self):
        return self._get_attribute(locator=self.__email_input, attribute='value')

    def is_login_google_second_page(self):
        return self._is_element_visible(self.__second_google_page_header)

    def is_login_facebook_second_page(self):
        return self._is_element_visible(self.__second_facebook_page_header)

    def is_error_message_displayed(self):
        return self._is_element_visible(self.__error_message)

    def is_email_field_red(self):
        return self._is_element_visible(self.__email_field_red)

    def is_password_field_red(self):
        return self._is_element_visible(self.__password_field_red)

    def is_error_triangle_displayed(self):
        return self._is_element_visible(self.__email_error_triangle)

    def is_password_eye_slashed(self):
        return self._is_element_visible(self.__slashed_eye)

    def is_password_eye_unslashed(self):
        return self._is_element_visible(self.__unslashed_eye)

    def is_inputed_password_shown(self):
        return self._is_element_visible(self.__shown_inputed_password)

    def is_inputed_password_hided(self):
        return self._is_element_visible(self.__hided_inputed_password)

    def is_logged_header_displayed(self):
        return self._is_element_visible(self.__logged_header)

    def is_title_of_cards_displayed(self):
        return self._is_element_visible(self.__title_of_cards_pricing)

    def is_logged_spider_displayed(self):
        return self._is_element_visible(self.__title_spider_page)

    def is_logged_checker_displayed(self):
        return self._is_element_visible(self.__title_checker_page)

    def is_logged_main_displayed(self):
        return self._is_element_visible(self.__title_main_page)
