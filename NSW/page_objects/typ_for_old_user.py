from selenium.webdriver.common.by import By

from NSW import constants
from NSW.environments import URLs
from NSW.utilities.web_ui.base_page import BasePage


class ThankYouPageForOldUser(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    __purchase_title = (By.CSS_SELECTOR, 'h1.typ_purchase__title')
    __purchase_title_party_icon = (__purchase_title[0], __purchase_title[1] + ' > i')
    __purchase_description = (By.CSS_SELECTOR, 'div.typ_purchase__description')
    __purchase_list_header = (By.CSS_SELECTOR, 'div.typ_purchase__list__header')
    __purchase_list_item = (By.CSS_SELECTOR, 'li.typ_purchase__list__item:nth-child({})')
    __purchase_list_description = (By.CSS_SELECTOR, 'div.typ_purchase__list__description')
    __contact_us_link = (__purchase_list_description[0], __purchase_list_description[1] + ' > a')

    def press_contact_us_link(self):
        self._click(self.__contact_us_link)
        self._wait_until_url_not_to_be(URLs.THANK_YOU_PRODUCT_SYNCHRO_PAGE_URL)
        return self

    def get_purchase_title(self):
        return self._get_text(self.__purchase_title)

    def get_purchase_description(self):
        return self._get_text(self.__purchase_description)

    def get_purchase_list_header(self):
        return self._get_text(self.__purchase_list_header)

    def get_purchase_list_item(self, item_id):
        return self._get_text((self.__purchase_list_header[0], self.__purchase_list_item[1].format(item_id)))

    def get_purchase_list_description(self):
        return self._get_text(self.__purchase_list_description)

    def is_purchase_title_party_icon_displayed(self):
        return self._is_element_visible(self.__purchase_title_party_icon)
