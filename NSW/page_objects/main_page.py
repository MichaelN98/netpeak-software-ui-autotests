from NSW.page_objects.popup_login import PopUpLogin
from NSW.utilities.web_ui.base_page import BasePage

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(self.driver, 10, 1)

    __logged_user_dropdown = (By.XPATH, "//a[@data-id='header-menu']")
    __title_main_page = (By.XPATH, "//div[@class='home-page__head__left']")
    __free_download_in_header = (By.XPATH, '//span[@class="header-btn-holder"]//a[contains(@class, "auth_button")]')
    __log_in_header = (By.XPATH, "//a[@class='auth_button']")
    __email_in_user_dropdown = (By.XPATH, '//ul[@class="header-submenu"]//span[contains(@class, "header-user-email")]')

    def click_login_in_header(self):
        self._click(self.__log_in_header)
        return PopUpLogin(self.driver)

    # def click_free_download_in_header(self):
    #     self._click(self.__free_download_in_header)

    def open_user_dropdown_menu(self):
        self._click(self.__logged_user_dropdown)
        return self

    def get_user_email(self):
        return self._get_text(self.__email_in_user_dropdown)

    def is_logged_main_displayed(self):
        return self._is_element_visible(self.__logged_user_dropdown)

    def is_title_main_displayed(self):
        return self._is_element_visible(self.__title_main_page)
