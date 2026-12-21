from selenium.common import TimeoutException
from selenium.webdriver.common.by import By

from NSW.environments import URLs
from NSW.page_objects.facebook_login_page import FacebookLoginPage
from NSW.page_objects.google_login_page import GoogleLoginPage
from NSW.page_objects.login_page import LoginPage
from NSW.utilities.web_ui.base_page import BasePage


class SignupFirstPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    __login_button = (By.CSS_SELECTOR, 'span.header-btn-holder > a')
    __nav_bar_brand_desc = (By.CSS_SELECTOR, 'span.navbar-brand > div.navbar-header__description')
    __nav_bar_login_desc = (By.CSS_SELECTOR, 'div.navbar-header_signup > div.navbar-header__description')

    __reg_title = (By.CSS_SELECTOR, '.reg__title')
    __reg_description = (By.CSS_SELECTOR, 'div.reg__description')

    __google_button = (By.CSS_SELECTOR, 'a#googleButton')
    __google_button_text = (By.CSS_SELECTOR, __google_button[1]+'>span')
    __facebook_button = (By.CSS_SELECTOR, 'a#facebookButton')
    __facebook_button_text = (By.CSS_SELECTOR, __facebook_button[1]+'>span')
    __separator_or = (By.CSS_SELECTOR, 'span.fastSignUp__separator__or')
    __email_button = (By.CSS_SELECTOR, 'button[class*="email_button"]')
    __email_button_text = (By.CSS_SELECTOR, __email_button[1]+'>span')

    __policy_and_terms_text = (By.CSS_SELECTOR, 'div.fastSignUp__form__privacyPolicyAndTermsOfUse')
    __terms_label_selector = '//label[@id="labelTerms"]'
    __terms_checkbox = (By.XPATH, __terms_label_selector + '//span[@class="NS-checkbox__fake"]')
    __terms_checkbox_red = (By.XPATH, __terms_label_selector + '//span[@class="NS-checkbox__fake error"]')
    __terms_label_text = (By.XPATH, __terms_label_selector + '//span[@class="reg__checkbox-text NS-checkbox__text"]')
    __terms_link_for_en_ip_user = (By.XPATH, __terms_label_selector + '//a')
    __terms_link_for_not_en_ip_user = (By.CSS_SELECTOR, __policy_and_terms_text[1] + ' > a#linkTermsOfUse')
    __policy_label_selector = '//label[@id="labelPolicy"]'
    __policy_checkbox = (By.XPATH, __policy_label_selector + '//span[@class="NS-checkbox__fake"]')
    __policy_checkbox_red = (By.XPATH, __policy_label_selector + '//span[@class="NS-checkbox__fake error"]')
    __policy_label_text = (By.XPATH, __policy_label_selector + '//span[@class="reg__checkbox-text NS-checkbox__text"]')
    __policy_link_for_en_ip_user = (By.XPATH, __policy_label_selector + '//a')
    __policy_link_for_not_en_ip_user = (By.CSS_SELECTOR, __policy_and_terms_text[1] + ' > a#linkPrivacyPolicy')
    __news_label_selector = '//label[@id="labelNews"]'
    __news_checkbox = (By.XPATH, __news_label_selector + '//span[@class="NS-checkbox__fake"]')
    __news_label_text = (By.XPATH, __news_label_selector + '//span[@class="reg__checkbox-text NS-checkbox__text"]')
    __policy_error = (By.CSS_SELECTOR, 'p.reg__policyError[style=""]')

    def get_login_button_name(self):
        return self._get_text(self.__login_button)

    def get_nav_bar_brand_desc_text(self):
        return self._get_text(self.__nav_bar_brand_desc)

    def get_nav_bar_login_desc_text(self):
        return self._get_text(self.__nav_bar_login_desc)

    def get_reg_title_text(self):
        return self._get_text(self.__reg_title)

    def get_reg_description_text(self):
        return self._get_text(self.__reg_description)

    def get_google_button_name(self):
        return self._get_text(self.__google_button_text)

    def get_facebook_button_name(self):
        return self._get_text(self.__facebook_button_text)

    def get_email_button_name(self):
        return self._get_text(self.__email_button_text)

    def get_separator_text(self):
        return self._get_text(self.__separator_or)

    def get_policy_and_terms_text(self):
        return self._get_text(self.__policy_and_terms_text)

    def get_terms_label_text(self):
        return self._get_text(self.__terms_label_text)

    def get_policy_label_text(self):
        return self._get_text(self.__policy_label_text)

    def get_login_button_name(self):
        return self._get_text(self.__login_button)

    def get_news_label_text(self):
        return self._get_text(self.__news_label_text)

    def get_policy_error_text(self):
        return self._get_text(self.__policy_error)

    def press_google_signup_button(self):
        self._click(self.__google_button)
        self._wait_until_url_not_to_be(URLs.SIGNUP_URL)
        return GoogleLoginPage(self.driver)

    def press_facebook_signup_button(self):
        self._click(self.__facebook_button)
        self._wait_until_url_not_to_be(URLs.SIGNUP_URL)
        return FacebookLoginPage(self.driver)

    def press_login_button(self):
        self._click(self.__login_button)
        self._wait_until_url_not_to_be(URLs.SIGNUP_URL)
        return LoginPage(self.driver)

    def press_email_signup_button(self):
        self._click(self.__email_button)
        return self

    def press_terms_link_for_en_ip_user(self):
        self._click(self.__terms_link_for_en_ip_user)
        return self

    def press_policy_link_for_en_ip_user(self):
        self._click(self.__policy_link_for_en_ip_user)
        return self

    def press_terms_link_for_not_en_ip_user(self):
        self._click(self.__terms_link_for_not_en_ip_user)
        return self

    def press_policy_link_for_not_en_ip_user(self):
        self._click(self.__policy_link_for_not_en_ip_user)
        return self

    def mark_terms_checkbox(self):
        try:
            self._fast_click(self.__terms_checkbox)
            return self
        except TimeoutException:
            return self

    def mark_policy_checkbox(self):
        try:
            self._fast_click(self.__policy_checkbox)
            return self
        except TimeoutException:
            return self

    def mark_news_checkbox(self):
        try:
            self._fast_click(self.__news_checkbox)
            return self
        except TimeoutException:
            return self

    def is_en_user(self):
        return all([self._is_element_visible_fast(self.__terms_checkbox),
                    self._is_element_visible_fast(self.__policy_checkbox),
                    self._is_element_visible_fast(self.__news_checkbox)])

    def is_terms_checkbox_red(self):
        return self._is_element_visible_fast(self.__terms_checkbox_red)

    def is_policy_checkbox_red(self):
        return self._is_element_visible_fast(self.__policy_checkbox_red)

    def is_news_checkbox_not_red(self):
        return self._is_element_visible_fast(self.__news_checkbox)
