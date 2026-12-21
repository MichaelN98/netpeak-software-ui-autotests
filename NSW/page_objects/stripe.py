from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from NSW.page_objects.ucp_licenses import UcpLicenses
from NSW.page_objects.ucp_subscriptions import UcpSubscription
from NSW.utilities.web_ui.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class Stripe(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(driver, 10)

    __stripe = (By.XPATH, "//div[@class='PaymentHeader']")
    __card_number = (By.XPATH, "//input[@id='cardNumber']")
    __card_expiry = (By.XPATH, "//input[@id='cardExpiry']")
    __card_cvc = (By.XPATH, "//input[@id='cardCvc']")
    __card_name = (By.XPATH, "//input[@id='billingName']")
    __stripe_subscribe = (By.XPATH, "//div[@class='SubmitButton-IconContainer']")
    __stripe_with_card = (By.XPATH, "//div[@class='FormFieldGroup']")
    __TYP_page = (By.XPATH, "//div[@class='typ_special__subtitle']")

    __price_starter_annual_NS_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-'
                                                            'content-center div.App.App--multiItem div.App-Overview div.'
                                                            'OrderSummaryColumn div.ProductSummary.is-clickable div.Product'
                                                            'Summary-info.is-clickable div.ProductSummary-amountsContainer '
                                                            'div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.'
                                                            'is-clickable span.ProductSummary-totalAmount.Text.Text-color--default'
                                                            '.Text-fontWeight--600.Text--tabularNumbers div.ProductSummaryTotalA'
                                                            'mount.flex-container.direction-row.align-items-baseline.wrap-wra'
                                                            'p div.mr2.flex-item.width-fixed > span:nth-child(1)')

    __price_advanced_annual_NS_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers div.ProductSummaryTotalAmount.flex-container.direction-row.align-items-baseline.wrap-wrap div.mr2.flex-item.width-fixed > span:nth-child(1)')
    __price_probounlde_annual_NS_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers div.ProductSummaryTotalAmount.flex-container.direction-row.align-items-baseline.wrap-wrap div.mr2.flex-item.width-fixed > span:nth-child(1)')
    __price_basic_annual_NC_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers div.ProductSummaryTotalAmount.flex-container.direction-row.align-items-baseline.wrap-wrap div.mr2.flex-item.width-fixed > span:nth-child(1)')
    __price_pro_annual_NC_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers div.ProductSummaryTotalAmount.flex-container.direction-row.align-items-baseline.wrap-wrap div.mr2.flex-item.width-fixed > span:nth-child(1)')
    __price_maxboundle_annual_NC_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn section.OrderDetails.App-Overview-OrderDetails.my6 ul.OrderDetails-items li.OrderDetails-item div.LineItem.flex-container.align-items-flex-start div.flex-container.justify-content-space-between.align-items-baseline.wrap-wrap.width-grow div.flex-container.wrap-wrap:nth-child(4) div.LineItem-amountDetail.flex-item.width-auto.flex-item-align-right span.Text.Text-color--gray400.Text-fontSize--12.Text-fontWeight--400 > span:nth-child(1)')

    __price_starter_lifetime_NS_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers > span:nth-child(1)')
    __price_advanced_lifetime_NS_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers > span:nth-child(1)')
    __price_proboundle_lifetime_NS_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers > span:nth-child(1)')
    __price_basic_lifetime_NC_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers > span:nth-child(1)')
    # __price_pro_lifetime_NC_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn section.OrderDetails.App-Overview-OrderDetails.my6 ul.OrderDetails-items li.OrderDetails-item div.LineItem.flex-container.align-items-flex-start div.flex-container.justify-content-space-between.align-items-baseline.wrap-wrap.width-grow div.ml2.flex-item.width-fixed:nth-child(6) span.Text.Text-color--default.Text-fontSize--14.Text-fontWeight--500.Text--tabularNumbers > span:nth-child(1)')
    __price_pro_lifetime_NC_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable > div.ProductSummary-amountsContainer')
    __price_maxboundle_lifetime_NC_in_stripe = (By.CSS_SELECTOR, 'div.App-Container.is-noBackground.flex-container.justify-content-center div.App.App--multiItem div.App-Overview div.OrderSummaryColumn div.ProductSummary.is-clickable div.ProductSummary-info.is-clickable div.ProductSummary-amountsContainer div.ProductSummary-totalsRead div.ProductSummary-totalAmountContainer.is-clickable span.ProductSummary-totalAmount.Text.Text-color--default.Text-fontWeight--600.Text--tabularNumbers > span:nth-child(1)')

    __header_menu = (By.XPATH, "//li[@id='header-menu']")
    __header_menu_access_product = (By.XPATH, "//body/div[5]/div[1]/nav[1]/div[1]/div[2]/ul[1]/li[7]/div[1]/ul[1]/li[4]/a[1]")
    __close_early_survey = (By.XPATH, "//button[@class='tf-v1-close tf-v1-close-icon']")
    __header_menu_subscriptions_and_billing = (By.XPATH, "//a[@href='/ucp/subscriptions']")

    __purchase_page = (By.XPATH, "//h1[@class='typ_purchase__title']")

    def is_purchase_page_displayed(self):
        is_purchase_page = self.__wait.until(
            EC.visibility_of_element_located(self.__purchase_page))
        return is_purchase_page.is_displayed()

    def is_TYP_page_displayed(self):
        return self._is_element_visible(self.__TYP_page)

    def is_stripe_displayed(self):
        is_stripe = self.__wait.until(
            EC.visibility_of_element_located(self.__stripe))
        return is_stripe.is_displayed()

    def set_card_number(self, number: str):
        self._send_keys(locator=self.__card_number, value=number)
        return self

    def set_card_expiry(self, year: str):
        self._send_keys(locator=self.__card_expiry, value=year)
        return self

    def set_card_cvc(self, number: str):
        self._send_keys(locator=self.__card_cvc, value=number)
        return self

    def set_card_name(self, number: str):
        self._send_keys(locator=self.__card_name, value=number)
        return self

    def click_button_subscribe(self):
        self._click(self.__stripe_subscribe)
        return Stripe(self.driver)

    def is_card_in_stripe_displayed(self):
        return self._is_element_visible(self.__stripe_with_card)

    def get_price_starter_annual_NS_in_stripe(self):
        return self._get_text(self.__price_starter_annual_NS_in_stripe)

    def get_price_advanced_annual_NS_in_stripe(self):
        return self._get_text(self.__price_advanced_annual_NS_in_stripe)

    def get_price_pro_boundle_annual_NS_in_stripe(self):
        return self._get_text(self.__price_probounlde_annual_NS_in_stripe)

    def get_price_basic_annual_NC_in_stripe(self):
        return self._get_text(self.__price_basic_annual_NC_in_stripe)

    def get_price_pro_annual_NC_in_stripe(self):
        return self._get_text(self.__price_pro_annual_NC_in_stripe)

    def get_price_max_boundle_annual_NC_in_stripe(self):
        return self._get_text(self.__price_maxboundle_annual_NC_in_stripe)

    def get_price_starter_lifetime_NS_in_stripe(self):
        return self._get_text(self.__price_starter_lifetime_NS_in_stripe)

    def get_price_advanced_lifetime_NS_in_stripe(self):
        return self._get_text(self.__price_advanced_lifetime_NS_in_stripe)

    def get_price_pro_boundle_lifetime_NS_in_stripe(self):
        return self._get_text(self.__price_proboundle_lifetime_NS_in_stripe)

    def get_price_basic_lifetime_NC_in_stripe(self):
        return self._get_text(self.__price_basic_lifetime_NC_in_stripe)

    def get_price_pro_lifetime_NC_in_stripe(self):
        return self._get_text(self.__price_pro_lifetime_NC_in_stripe)

    def get_price_max_boundle_lifetime_NC_in_stripe(self):
        return self._get_text(self.__price_maxboundle_lifetime_NC_in_stripe)

    def click_button_menu_dropdown(self):
        self._click(self.__header_menu)
        return Stripe(self.driver)

    def click_button_menu_dropdown_access_product(self):
        self._click(self.__header_menu_access_product)
        return UcpLicenses(self.driver)

    def click_button_menu_dropdown_subscriptions_billing(self):
        self._click(self.__header_menu_subscriptions_and_billing)
        return UcpSubscription(self.driver)

    def click_close_early_survey(self):
        self._click(self.__close_early_survey)
        return Stripe(self.driver)

