from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

# from NSW.page_objects.stripe import Stripe
from NSW.utilities.web_ui.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class ThankYouPurchasePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(self.driver, 20, 10)

    __purchase_page = (By.XPATH, "//h1[@class='typ_purchase__title']")

    def is_purchase_page_displayed(self):
        is_purchase_page = self.__wait.until(
            EC.visibility_of_element_located(self.__purchase_page))
        return is_purchase_page.is_displayed()





