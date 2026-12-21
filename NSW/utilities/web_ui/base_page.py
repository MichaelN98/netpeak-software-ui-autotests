import os
import requests
from selenium.common import TimeoutException, ElementClickInterceptedException
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import mysql.connector

from NSW.constants import DOMAIN
from NSW.helpers.scrolling_helper import ScrollingHelper
import datetime


class BasePage:
    def __init__(self, driver):
        self.driver: WebDriver = driver
        self.__wait = WebDriverWait(self.driver, 10, 1)
        self.__fast_wait = WebDriverWait(self.driver, 2, 0.5)
        self.__long_wait = WebDriverWait(self.driver, 20, 2)
        self.scrolling_helper = ScrollingHelper(self.driver)

    __page_description = (By.CSS_SELECTOR, 'meta[name="description"]')
    __coockie_popup = (By.CSS_SELECTOR, 'button[type="button"].cookie-popup__btn-allow')
    # __log_in_header = (By.XPATH, "//a[@class='auth_button']")

    def _wait_until_element_located(self, locator):
        return self.__wait.until(EC.presence_of_element_located(locator))

    def _wait_until_element_to_be_clickable(self, locator):
        return self.__wait.until(EC.element_to_be_clickable(locator))

    def _fast_wait_until_element_to_be_clickable(self, locator):
        return self.__fast_wait.until(EC.element_to_be_clickable(locator))

    def _wait_until_element_visible(self, locator):
        return self.__wait.until(EC.visibility_of_element_located(locator))

    def _fast_wait_until_element_visible(self, locator):
        return self.__fast_wait.until(EC.visibility_of_element_located(locator))

    def _long_wait_until_element_visible(self, locator):
        return self.__long_wait.until(EC.visibility_of_element_located(locator))

    def _wait_until_url_to_be(self, url):
        try:
            self.__wait.until(EC.url_to_be(url))
            return True
        except TimeoutException:
            return None

    def _wait_until_url_not_to_be(self, url):
        try:
            self.__wait.until_not(EC.url_to_be(url))
        except TimeoutException:
            return None

    def _wait_until_url_not_to_contain(self, url):
        try:
            self.__wait.until_not(EC.url_contains(url))
        except TimeoutException:
            return None

    def _clear(self, locator):
        element = self.__wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(Keys.END, Keys.BACK_SPACE * len(self._get_attribute(locator=locator, attribute='value')))

    def _send_keys(self, locator, value, is_clear=False):
        element = self._wait_until_element_visible(locator)
        if is_clear:
            self._clear(locator)
        element.send_keys(value)

    def _force_send_keys(self, value):
        self.driver.execute_script(f'document.activeElement.value = "{value}";')

    def _click(self, locator):
        try:
            self._wait_until_element_to_be_clickable(locator).click()
        except ElementClickInterceptedException:
            self._click(locator)
        except TimeoutException:
            self._wait_until_element_visible(locator).click()

    def _fast_click(self, locator):
        try:
            self._fast_wait_until_element_to_be_clickable(locator).click()
        except ElementClickInterceptedException:
            self._click(locator)

    def _open_new_tab(self):
        self.driver.switch_to.new_window('tab')

    def _switch_to_tab(self, tab_index):
        window_handles = self.driver.window_handles
        self.driver.switch_to.window(window_handles[tab_index])
        return self

    def _switch_to_frame(self, frame_index):
        self.driver.switch_to.frame(frame_index)
        return self

    def _close_current_tab(self):
        self.driver.close()
        return self

    def _open_url(self, url):
        self.driver.get(url)

    def _back(self):
        self.driver.back()

    def _get_text(self, locator):
        try:
            return self._wait_until_element_visible(locator).text
        except TimeoutException:
            return None

    def _get_text_from_field(self, locator):
        return self._wait_until_element_visible(locator).get_attribute('value')

    def _get_attribute(self, locator, attribute):
        return self._wait_until_element_visible(locator).get_attribute(attribute)

    def _get_current_url(self):
        return self.driver.current_url

    def _get_title(self):
        return self.driver.title

    def _get_description(self):
        description_element: WebElement = self.__wait.until(EC.presence_of_element_located(self.__page_description))
        return description_element.get_attribute('content')

    def _hover_element(self, locator):
        hover = ActionChains(self.driver).move_to_element(self._wait_until_element_visible(locator))
        hover.perform()

    def _is_element_visible(self, locator):
        try:
            self._wait_until_element_visible(locator)
            return True
        except TimeoutException:
            return False

    def _is_element_visible_fast(self, locator):
        try:
            self._fast_wait_until_element_visible(locator)
            return True
        except TimeoutException:
            return False

    def _is_element_visible_long(self, locator):
        try:
            self._long_wait_until_element_visible(locator)
            return True
        except TimeoutException:
            return False

    def _is_enabled(self, locator) -> bool:
        return self._wait_until_element_visible(locator).is_enabled()

    def _accept_cookies(self):
        try:
            self._click(locator=self.__coockie_popup)
        except TimeoutException:
            pass
        return self

    @staticmethod
    def _get_url_status_code(url):
        response = requests.get(url)
        return response.status_code

    @staticmethod
    def _execute_sql_query(query):
        if 'test1' in DOMAIN:
            database = 'netpeak_software_test1'
        else:
            database = 'netpeak_software_stage'
        cnx = mysql.connector.connect(user=os.getenv('DB_USER'), password=os.getenv('DB_PASSWORD'),
                                      host=os.getenv('DB_HOST'), port=os.getenv('DB_PORT', '3306'),
                                      database=database)
        cursor = cnx.cursor()
        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def _get_current_datetime(format: str):
        return datetime.datetime.today().strftime(format)

