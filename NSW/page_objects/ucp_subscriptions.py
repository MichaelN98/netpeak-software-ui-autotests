from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from NSW.utilities.web_ui.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class UcpSubscription(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(self.driver, 20, 10)

    __h1_subscription = (By.XPATH, '//h1[@class="header__title"]')

    __starter_subscription = (By.XPATH, "//span[@class='bottom-buttons__info' and contains(text(),'Starter')]")
    __advanced_subscription = (By.XPATH, "//span[@class='bottom-buttons__info' and contains(text(),'Advanced')]")
    __proboundle_subscription = (By.XPATH, "//span[@class='bottom-buttons__info' and contains(text(),'Pro Bundle')]")

    __basic_subscription = (By.XPATH, "//span[@class='bottom-buttons__info' and contains(text(),'Basic')]")
    __pro_subscription = (By.XPATH, "//span[@class='bottom-buttons__info' and contains(text(),'Pro')]")
    __maxboundle_subscription = (By.XPATH, "//span[@class='bottom-buttons__info' and contains(text(),'Max Bundle')]")

    __1_user_subscription = (By.XPATH, "//span[@class='bottom-buttons__title' and contains(text(),'1 User')]")

    __1_year_subscription = (By.XPATH, "//span[@class='bottom-buttons__info' and contains(text(),' 1 year ')]")


    def is_h1_subscription_displayed(self):
        return self._is_element_visible_long(self.__h1_subscription)

    def is_starter_plan_subscription_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__starter_subscription))
        return starter_license.is_displayed()

    def is_user_1user_subscription_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__1_user_subscription))
        return starter_license.is_displayed()

    def is_term_1year_subscription_displayed(self):
        starter_license = self.__wait.until(EC.visibility_of_element_located(self.__1_year_subscription))
        return starter_license.is_displayed()

    def is_advanced_plan_subscription_displayed(self):
        advanced_plan = self.__wait.until(EC.visibility_of_element_located(self.__advanced_subscription))
        return advanced_plan.is_displayed()

    def is_proboundle_NS_plan_subscription_displayed(self):
        proboundle_plan = self.__wait.until(EC.visibility_of_element_located(self.__proboundle_subscription))
        return proboundle_plan.is_displayed()

    def is_basic_plan_subscription_displayed(self):
        basic_plan = self.__wait.until(EC.visibility_of_element_located(self.__basic_subscription))
        return basic_plan.is_displayed()

    def is_pro_plan_NC_subscription_displayed(self):
        pro_plan = self.__wait.until(EC.visibility_of_element_located(self.__pro_subscription))
        return pro_plan.is_displayed()

    def is_maxboundle_NC_plan_subscription_displayed(self):
        maxboundle_plan = self.__wait.until(EC.visibility_of_element_located(self.__maxboundle_subscription))
        return maxboundle_plan.is_displayed()
