from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

# from NSW.page_objects.stripe import Stripe
from NSW.utilities.web_ui.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class ThankYouPurchasePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(self.driver, 20, 10)

    _download_page_h1 = (By.XPATH, "//h1[@class='header-responsive text-center new_download__title']")

    def is_h1_download_page_displayed(self):
        return self._is_element_visible_long(self._download_page_h1)

