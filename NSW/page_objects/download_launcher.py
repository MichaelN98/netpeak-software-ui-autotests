from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

# from NSW.page_objects.stripe import Stripe
from NSW.utilities.web_ui.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class DownloadLauncher(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(driver, 10)

    __download_page = (By.XPATH, "//div[@class='typ_special__subtitle']")

    def is_download_launcher_displayed(self):
        is_download_launcher = self.__wait.until(
            EC.visibility_of_element_located(self.__download_page))
        return is_download_launcher.is_displayed()