from selenium.webdriver.common.by import By
from NSW.utilities.web_ui.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class UcpLicenses(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(self.driver, 20, 10)

    __h1_licenses = (By.XPATH, "//h1[@class='licenses__heading']")
    __starter_license = (By.XPATH, "//div[contains(text(),'Starter')]")
    __advanced_license = (By.XPATH, "//div[contains(text(),'Advanced')]")
    __pro_NS_license = (By.XPATH, "//div[contains(text(),'Pro')]")
    __basic_NC_license = (By.XPATH, "//div[contains(text(),'Basic')]")
    __pro_NC_license = (By.XPATH, "//div[contains(text(),'Pro')]")

    __license_lifetime_year100 = (By.XPATH, "//td[contains(text(),'2123')]")

    def is_h1_licenses_displayed(self):
        return self._is_element_visible_long(self.__h1_licenses)

    def is_starter_license_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__starter_license))
        return starter_license.is_displayed()

    def is_advanced_license_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__advanced_license))
        return starter_license.is_displayed()

    def is_pro_NS_license_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__pro_NS_license))
        return starter_license.is_displayed()

    def is_basic_NC_license_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__basic_NC_license))
        return starter_license.is_displayed()

    def is_pro_NC_license_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__pro_NC_license))
        return starter_license.is_displayed()

    def is_license_lifetime_year100_displayed(self):
        license_lifetime_year100 = self.__wait.until(EC.visibility_of_element_located(self.__license_lifetime_year100))
        return license_lifetime_year100.is_displayed()

