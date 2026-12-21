import time

from selenium.webdriver.common.by import By

from NSW.environments import URLs
from NSW.utilities.web_ui.base_page import BasePage


class ThankYouPageForNewUser(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    __typeform_survey = (By.XPATH, '//iframe[contains(@title, "Early Survey")]')
    __survey_checkbox = (By.XPATH, '//div[@role="checkbox"][{}]')
    __survey_radiobutton = (By.XPATH, '//div[@role="radio"][{}]')
    __survey_ok_button = (By.XPATH, '//button[contains(@data-qa, "ok-button")]')
    __survey_submit_button = (By.XPATH, '//button[contains(@data-qa, "submit-button")]')
    __close_survey_button = (By.XPATH, '//button[contains(@class, "close-icon")]')
    __form = (By.CSS_SELECTOR, 'div.typ_special')

    __special_title = (By.CSS_SELECTOR, 'div.typ_special__subtitle')
    __special_title_hourglass_icon = (By.CSS_SELECTOR, 'i.NS-emoji__hourglass')

    __special_desc = (By.CSS_SELECTOR, 'div.typ_special__description')
    __special_step_1 = (By.XPATH, '//div[@class ="typ_special__steps__card"][1]/'
                                  'div[@class="typ_special__steps__card__title"]')
    __special_step_2 = (By.XPATH, '//div[@class ="typ_special__steps__card"][2]/'
                                  'div[@class="typ_special__steps__card__title"]')
    __special_step_3 = (By.XPATH, '//div[@class ="typ_special__steps__card"][3]/'
                                  'div[@class="typ_special__steps__card__title"]')

    __restart_button = (By.CSS_SELECTOR, 'a.typ_special__description__button')
    __restart_button_name = (__restart_button[0], __restart_button[1] + ' > span:nth-child(3)')
    __restart_button_icon = (__restart_button[0], __restart_button[1] + ' > i')

    __got_questions_title = (By.CSS_SELECTOR, 'h2.typ_special__subtitle')
    __got_questions_description = (By.CSS_SELECTOR, 'div.typ_special__title')

    __got_questions_support_block = (By.XPATH, '//div[contains(@class,"quick-links__item")][1]')
    __got_questions_support_block_title = (__got_questions_support_block[0], __got_questions_support_block[1] +
                                           '/h3[contains(@class, "block-header")]')
    __got_questions_support_block_description = (__got_questions_support_block[0], __got_questions_support_block[1]
                                                 + '/p')
    __got_questions_support_block_link_name = (__got_questions_support_block[0], __got_questions_support_block[1] +
                                               '/span')

    __got_questions_email_block = (By.XPATH, '//div[contains(@class,"quick-links__item")][2]')
    __got_questions_email_block_title = (__got_questions_email_block[0], __got_questions_email_block[1] +
                                         '/h3[contains(@class, "block-header")]')
    __got_questions_email_block_description = (__got_questions_email_block[0], __got_questions_email_block[1] + '/p')
    __got_questions_email_block_link = (__got_questions_email_block[0], __got_questions_email_block[1] + '/a')
    __got_questions_email_block_link_name = (__got_questions_email_block[0], __got_questions_email_block[1] + '/span')

    __got_questions_client_block = (By.XPATH, '//div[contains(@class,"quick-links__item")][3]')
    __got_questions_client_block_title = (__got_questions_client_block[0], __got_questions_client_block[1] +
                                          '/h3[contains(@class, "block-header")]')
    __got_questions_client_block_description = (__got_questions_client_block[0], __got_questions_client_block[1] + '/p')
    __got_questions_client_block_link = (__got_questions_client_block[0], __got_questions_client_block[1] +
                                              '/a')
    __got_questions_client_block_link_name = (__got_questions_client_block[0], __got_questions_client_block[1] +
                                              '/span')

    def switch_to_typeform(self):
        self._switch_to_frame(0)
        return self

    def choose_survey_checkbox(self, item):
        self._click((self.__survey_checkbox[0], self.__survey_checkbox[1].format(item)))
        return self

    def choose_survey_radio_button(self, item):
        self._click((self.__survey_radiobutton[0], self.__survey_radiobutton[1].format(item)))
        return self

    def press_survey_ok_button(self):
        self._click(self.__survey_ok_button)
        return self

    def press_survey_submit_button(self):
        self._click(self.__survey_submit_button)
        return self

    def press_got_questions_support_block_link(self):
        self._click(self.__got_questions_support_block)
        self._wait_until_url_not_to_contain(URLs.THANK_YOU_DOWNLOAD_PAGE_URL)
        return self

    def close_typeform_survey(self):
        self._click(self.__close_survey_button)
        time.sleep(1)

    def is_typeform_survey_displayed(self):
        return self._is_element_visible(self.__typeform_survey)

    def get_special_title(self):
        return self._get_text(self.__special_title)

    def get_special_description(self):
        return self._get_text(self.__special_desc)

    def get_restart_button_name(self):
        return self._get_text(self.__restart_button_name)

    def get_special_step_1(self):
        return self._get_text(self.__special_step_1)

    def get_special_step_2(self):
        return self._get_text(self.__special_step_2)

    def get_special_step_3(self):
        return self._get_text(self.__special_step_3)

    def get_got_questions_block_title(self):
        return self._get_text(self.__got_questions_title)

    def get_got_questions_block_description(self):
        return self._get_text(self.__got_questions_description)

    def get_got_questions_support_block_title(self):
        return self._get_text(self.__got_questions_support_block_title)

    def get_got_questions_support_block_description(self):
        return self._get_text(self.__got_questions_support_block_description)

    def get_got_questions_support_block_link_name(self):
        return self._get_text(self.__got_questions_support_block_link_name)

    def get_got_questions_email_block_title(self):
        return self._get_text(self.__got_questions_email_block_title)

    def get_got_questions_email_block_description(self):
        return self._get_text(self.__got_questions_email_block_description)

    def get_got_questions_email_block_link_name(self):
        return self._get_text(self.__got_questions_email_block_link_name)

    def get_got_questions_client_block_title(self):
        return self._get_text(self.__got_questions_client_block_title)

    def get_got_questions_client_block_description(self):
        return self._get_text(self.__got_questions_client_block_description)

    def get_got_questions_client_block_link_name(self):
        return self._get_text(self.__got_questions_client_block_link_name)

    def get_got_questions_email_block_link(self):
        return self._get_attribute(locator=self.__got_questions_email_block_link, attribute='href')

    def get_got_questions_client_block_link(self):
        return self._get_attribute(locator=self.__got_questions_client_block_link, attribute='href')

    def is_special_title_hourglass_icon_present(self):
        return self._is_element_visible(self.__special_title_hourglass_icon)

    @staticmethod
    def get_expected_url_for_authorized_user(email: str):
        percent_encoded_email = email.replace('+', '%2B').replace('@', '%40')
        return URLs.THANK_YOU_DOWNLOAD_PAGE_URL + f'?email={percent_encoded_email}'
