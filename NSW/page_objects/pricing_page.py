from telnetlib import EC

from selenium.webdriver import ActionChains

from NSW.helpers.scrolling_helper import ScrollingHelper
from NSW.page_objects.popup_login import PopUpLogin
from NSW.page_objects.popup_signup_first_page import PopUpSignUpFirstPage
from NSW.page_objects.stripe import Stripe
from NSW.page_objects.typ_download_page import ThankYouPurchasePage
from NSW.utilities.web_ui.base_page import BasePage

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PricingPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.__wait = WebDriverWait(self.driver, 10, 5)
        self.actions = ActionChains(self.driver)
        from NSW.helpers.scrolling_helper import ScrollingHelper
        self.scrolling_helper = ScrollingHelper(self.driver)

    __title_of_cards = (By.XPATH, "//div[@id='periods_card_title']")
    __tab_NS = (By.XPATH, "//body/div[5]/div[1]/div[1]/section[1]/div[1]/div[1]")
    __tab_NC = (By.XPATH, "//body/div[5]/div[1]/div[2]/section[1]/div[1]/div[2]/div[1]")
    __tab_NS_active = (By.XPATH, "//div[@class='pricing__tabs__item pricing__tabs__item__spider active']")
    __tab_NC_active = (By.XPATH, "//div[@class='pricing__tabs__item pricing__tabs__item__checker active']")
    __radiobutton_lifetime = (By.XPATH, "//label[contains(@class, 'product__tariff__radio--label')][2]")
    __radiobutton_annual = (By.XPATH, "//label[contains(@class, 'product__tariff__radio--label')][1]")
    __description_tariffs_lifetime = (By.XPATH, "//div[@class='plan_card__description plan_card__description_price']")
    __description_tariffs_annual = (By.XPATH, "//div[@class='plan_card__description plan_card__description_price']")


    __button_mac = (By.XPATH, "//body[1]/div[5]/div[1]/div[2]/section[2]/div[1]/div[1]/div[1]/div[1]/div[5]/label[2]/span[2]")
    # __button_windows = (By.XPATH, "//body[1]/div[5]/div[1]/div[1]/section[2]/div[1]/div[1]/div[1]/div[1]/div[5]/label[1]/span[2]")
    __button_windows = (By.XPATH, "//body/div[5]/div[1]/div[2]/section[2]/div[1]/div[1]/div[1]/div[1]/div[5]/label[1]/span[1]")
    __planned_version = (By.XPATH, "//span[@class='plan_card__features__item__value--planed']")
    __check_mark_js = (By.XPATH, "//body/div[5]/div[1]/div[1]/section[2]/div[1]/div[2]/div[2]/div[4]/div[2]/i[1]")
    __header_download_page = (By.XPATH, "//body/div[5]/div[1]/nav[1]/div[1]/div[2]/ul[1]/li[6]/span[1]/a[1]")

    __straight_our_users_block = (By.XPATH, "//h2[@class='home-page__reviews__title home-page__reviews__title__en']")
    __frequently_asked_questions_block = (By.XPATH, "//h2[@class='faq__title']")
    __have_questions_block = (By.XPATH, "//h2[@class='pricing__consultation__title']")
    __need_help_block = (By.XPATH, "//h2[@class='pricing__support__title']")

    __try_for_free_block = (By.XPATH, "//div[@class='pricing__main__trial__top']")


    __logo1_NS = (By.XPATH, "//div[@class='pricing__tabs__item__title']//*[name()='svg'][@class='spider_svg']")
    __logo_starter_NS = (By.XPATH, "//div[@class='pricing__tabs__item__title']//*[name()='svg'][@class='spider_svg']")
    __logo_advanced_NS = (
    By.XPATH, "//div[@class='plan_card plan_card__recommend']//*[name()='svg'][@class='spider_svg']")
    __logo_pro_boundle_NS = (
    By.XPATH, "//div[@class='plan_card plan_card__bundle']//*[name()='svg'][@class='spider_svg']")

    __logo1_NC = (By.XPATH, "//div[@class='pricing__tabs__item__title']//*[name()='svg'][@class='checker_svg']")
    __logo_basic_NC = (By.XPATH, "//div[@class='plan_card__title']//*[name()='svg'][@class='checker_svg']")
    __logo_pro_NC = (By.XPATH, "//div[@class='plan_card plan_card__recommend']//*[name()='svg'][@class='checker_svg']")
    __logo_max_boundle_NC = (
    By.XPATH, "//div[@class='plan_card plan_card__bundle']//*[name()='svg'][@class='checker_svg']")

    __die_we_recommended = (By.XPATH, "//div[@class='plan_card__recommend__notification']")

    __descriptionn_card_starter_annual = (By.XPATH, "//div[@id='spider_starter_annual_description']")
    __descriptionn_card_advanced_annual = (By.XPATH, "//div[@id='spider_advanced_annual_description']")
    __descriptionn_card_pro_boundle_annual = (By.XPATH, "//div[@id='spider_proBundle_annual_description']")

    __descriptionn_card_basic_annual = (By.XPATH, "//div[@id='checker_basic_annual_description']")
    __descriptionn_card_pro_annual = (By.XPATH, "//div[@id='checker_pro_annual_description']")
    __descriptionn_card_max_boundle_annual = (By.XPATH, "//div[@id='checker_maxBundle_annual_description']")


    __descriptionn_card_starter_lifetime = (By.XPATH, "//div[@id='spider_starter_lifetime_description']")
    __descriptionn_card_advanced_lifetime = (By.XPATH, "//div[@id='spider_advanced_lifetime_description']")
    __descriptionn_card_pro_boundle_lifetime = (By.XPATH, "//div[@id='spider_proBundle_lifetime_description']")

    __descriptionn_card_basic_lifetime = (By.XPATH, "//div[@id='checker_basic_lifetime_description']")
    __descriptionn_card_pro_lifetime = (By.XPATH, "//div[@id='checker_pro_lifetime_description']")
    __descriptionn_card_max_boundle_lifetime = (By.XPATH, "//div[@id='checker_maxBundle_lifetime_description']")

    __descriptionn_card_plan_pricing = (By.XPATH, "//div[@id='periods_card_description']")

    __log_in_header = (By.XPATH, "//a[@class='auth_button']")


    __price_starter_annual_NS = (By.XPATH, "//div[contains(text(),'$7')]")
    __price_advanced_annual_NS = (By.XPATH, "//div[contains(text(),'$12')]")
    __price_pro_boundle_annual_NS = (By.XPATH, "//div[contains(text(),'$22')]")

    __price_2users_starter_annual_NS = (By.XPATH, "//div[contains(text(),'$11.2')]")
    __price_2users_advanced_annual_NS = (By.XPATH, "//div[contains(text(),'$19.2')]")
    __price_2users_pro_boundle_annual_NS = (By.XPATH, "//div[contains(text(),'$35.2')]")

    __price_3users_starter_annual_NS = (By.XPATH, "//div[contains(text(),'$16.8')]")
    __price_3users_advanced_annual_NS = (By.XPATH, "//div[contains(text(),'$28.8')]")
    __price_3users_pro_boundle_annual_NS = (By.XPATH, "//div[contains(text(),'$52.8')]")

    __price_4users_starter_annual_NS = (By.XPATH, "//div[contains(text(),'$22.4')]")
    __price_4users_advanced_annual_NS = (By.XPATH, "//div[contains(text(),'$38.4')]")
    __price_4users_pro_boundle_annual_NS = (By.XPATH, "//div[contains(text(),'$70.4')]")

    __price_5users_starter_annual_NS = (By.XPATH, "//div[contains(text(),'$28')]")
    __price_5users_advanced_annual_NS = (By.XPATH, "//div[contains(text(),'$48')]")
    __price_5users_pro_boundle_annual_NS = (By.XPATH, "//div[contains(text(),'$88')]")

    __price_10users_starter_annual_NS = (By.XPATH, "//div[contains(text(),'$56')]")
    __price_10users_advanced_annual_NS = (By.XPATH, "//div[contains(text(),'$96')]")
    __price_10users_pro_boundle_annual_NS = (By.XPATH, "//div[contains(text(),'$176')]")

    __price_2users_starter_lifetime_NS = (By.XPATH, "//div[contains(text(),'$336')]")
    __price_2users_advanced_lifetime_NS = (By.XPATH, "//div[contains(text(),'$576')]")
    __price_2users_pro_boundle_lifetime_NS = (By.XPATH, "//div[contains(text(),'$1056')]")

    __price_3users_starter_lifetime_NS = (By.XPATH, "//div[contains(text(),'$504')]")
    __price_3users_advanced_lifetime_NS = (By.XPATH, "//div[contains(text(),'$864')]")
    __price_3users_pro_boundle_lifetime_NS = (By.XPATH, "//div[contains(text(),'$1584')]")

    __price_4users_starter_lifetime_NS = (By.XPATH, "//div[contains(text(),'$672')]")
    __price_4users_advanced_lifetime_NS = (By.XPATH, "//div[contains(text(),'$1152')]")
    __price_4users_pro_boundle_lifetime_NS = (By.XPATH, "//div[contains(text(),'$2112')]")

    __price_5users_starter_lifetime_NS = (By.XPATH, "//div[contains(text(),'$840')]")
    __price_5users_advanced_lifetime_NS = (By.XPATH, "//div[contains(text(),'$1440')]")
    __price_5users_pro_boundle_lifetime_NS = (By.XPATH, "//div[contains(text(),'$2640')]")

    __price_10users_starter_lifetime_NS = (By.XPATH, "//div[contains(text(),'$1680')]")
    __price_10users_advanced_lifetime_NS = (By.XPATH, "//div[contains(text(),'$2880')]")
    __price_10users_pro_boundle_lifetime_NS = (By.XPATH, "//div[contains(text(),'$5280')]")



    __price_2users_basic_annual_NC = (By.XPATH, "//div[contains(text(),'$12.8')]")
    __price_2users_pro_annual_NC = (By.XPATH, "//div[contains(text(),'$35.2')]")
    __price_2users_max_boundle_annual_NC = (By.XPATH, "//div[contains(text(),'$48')]")

    __price_3users_basic_annual_NC = (By.XPATH, "//div[contains(text(),'$19.2')]")
    __price_3users_pro_annual_NC = (By.XPATH, "//div[contains(text(),'$52.8')]")
    __price_3users_max_boundle_annual_NC = (By.XPATH, "//div[contains(text(),'$72')]")

    __price_4users_basic_annual_NC = (By.XPATH, "//div[contains(text(),'$25.6')]")
    __price_4users_pro_annual_NC = (By.XPATH, "//div[contains(text(),'$70.4')]")
    __price_4users_max_boundle_annual_NC = (By.XPATH, "//div[contains(text(),'$96')]")

    __price_5users_basic_annual_NC = (By.XPATH, "//div[contains(text(),'$32')]")
    __price_5users_pro_annual_NC = (By.XPATH, "//div[contains(text(),'$88')]")
    __price_5users_max_boundle_annual_NC = (By.XPATH, "//div[contains(text(),'$120')]")

    __price_10users_basic_annual_NC = (By.XPATH, "//div[contains(text(),'$64')]")
    __price_10users_pro_annual_NC = (By.XPATH, "//div[contains(text(),'$176')]")
    __price_10users_max_boundle_annual_NC = (By.XPATH, "//div[contains(text(),'$240')]")

    __price_2users_basic_lifetime_NC = (By.XPATH, "//div[contains(text(),'$384')]")
    __price_2users_pro_lifetime_NC = (By.XPATH, "//div[contains(text(),'$1056')]")
    __price_2users_max_boundle_lifetime_NC = (By.XPATH, "//div[contains(text(),'$1440')]")

    __price_3users_basic_lifetime_NC = (By.XPATH, "//div[contains(text(),'$576')]")
    __price_3users_pro_lifetime_NC = (By.XPATH, "//div[contains(text(),'$1584')]")
    __price_3users_max_boundle_lifetime_NC = (By.XPATH, "//div[contains(text(),'$2160')]")

    __price_4users_basic_lifetime_NC = (By.XPATH, "//div[contains(text(),'$768')]")
    __price_4users_pro_lifetime_NC = (By.XPATH, "//div[contains(text(),'$2112')]")
    __price_4users_max_boundle_lifetime_NC = (By.XPATH, "//div[contains(text(),'$2880')]")

    __price_5users_basic_lifetime_NC = (By.XPATH, "//div[contains(text(),'$960')]")
    __price_5users_pro_lifetime_NC = (By.XPATH, "//div[contains(text(),'$2640')]")
    __price_5users_max_boundle_lifetime_NC = (By.XPATH, "//div[contains(text(),'$3600')]")

    __price_10users_basic_lifetime_NC = (By.XPATH, "//div[contains(text(),'$1920')]")
    __price_10users_pro_lifetime_NC = (By.XPATH, "//div[contains(text(),'$5280')]")
    __price_10users_max_boundle_lifetime_NC = (By.XPATH, "//div[contains(text(),'$7200')]")



    __price_basic_annual_NC = (By.XPATH, "//div[contains(text(),'$8')]")
    __price_pro_annual_NC = (By.XPATH, "//div[contains(text(),'$22')]")
    __price_max_boundle_annual_NC = (By.XPATH, "//div[contains(text(),'$30')]")

    __price_starter_lifetime_NS = (By.XPATH, "//div[contains(text(),'$168')]")
    __price_advanced_lifetime_NS = (By.XPATH, "//div[contains(text(),'$288')]")
    __price_pro_boundle_lifetime_NS = (By.XPATH, "//div[contains(text(),'$528')]")

    __price_basic_lifetime_NC = (By.XPATH, "//div[contains(text(),'$192')]")
    __price_pro_lifetime_NC = (By.XPATH, "//div[contains(text(),'$528')]")
    __price_max_boundle_lifetime_NC = (By.XPATH, "//div[contains(text(),'$720')]")

    __button_buy_now_advanced_NS_logged = (By.XPATH, "//a[@id='spider_advanced_annual_buy']")
    __button_buy_now_starter_NS_logged = (By.XPATH, "//a[@id='spider_starter_annual_buy']")
    __button_buy_now_pro_boundle_NS_logged = (By.XPATH, "//a[@id='spider_proBundle_annual_buy']")

    __button_buy_now_lifetime_advanced_NS_logged = (By.XPATH, "//a[@id='spider_advanced_lifetime_buy']")
    __button_buy_now_lifetime_starter_NS_logged = (By.XPATH, "//a[@id='spider_starter_lifetime_buy']")
    __button_buy_now_lifetime_pro_boundle_NS_logged = (By.XPATH, "//a[@id='spider_proBundle_lifetime_buy']")

    __button_buy_now_advanced_NS = (By.XPATH, "//a[@id='spider_advanced_annual_signup']")
    __button_buy_now_starter_NS = (By.XPATH, "//a[@id='spider_starter_annual_signup']")
    __button_buy_now_pro_boundle_NS = (By.XPATH, "//a[@id='spider_proBundle_annual_signup']")

    __button_buy_now_basic_NC = (By.XPATH, "//a[@id='checker_basic_annual_signup']")
    __button_buy_now_pro_NC = (By.XPATH, "//a[@id='checker_pro_annual_signup']")
    __button_buy_now_max_boundle_NC = (By.XPATH, "//a[@id='checker_maxBundle_annual_signup']")

    __button_buy_now_basic_NC_logged = (By.XPATH, "//a[@id='checker_basic_annual_buy']")
    __button_buy_now_pro_NC_logged = (By.XPATH, "//a[@id='checker_pro_annual_buy']")
    __button_buy_now_max_boundle_NC_logged = (By.XPATH, "//a[@id='checker_maxBundle_annual_buy']")

    __button_buy_now_lifetime_basic_NC_logged = (By.XPATH, "//a[@id='checker_basic_lifetime_buy']")
    __button_buy_now_lifetime_pro_NC_logged = (By.XPATH, "//a[@id='checker_pro_lifetime_buy']")
    __button_buy_now_lifetime_max_boundle_NC_logged = (By.XPATH, "//a[@id='checker_maxBundle_lifetime_buy']")

    __dropdown_users_starter_annual_NS = (By.CSS_SELECTOR, '#spider_starter_annual > div > label > '
                                                           'div > div.NS-dropdown__head.NS-label__input')
    __dropdown_users_advanced_annual_NS = (By.CSS_SELECTOR, '#spider_advanced_annual > div.plan_card__wrap > label > '
                                                            'div > div.NS-dropdown__head.NS-label__input')
    __dropdown_users_pro_boundle_annual_NS = (By.CSS_SELECTOR, '#spider_proBundle_annual > div > label > div > '
                                                               'div.NS-dropdown__head.NS-label__input')

    __dropdown_users_basic_annual_NC = (By.CSS_SELECTOR, '#checker_basic_annual > div > label > div >'
                                                         ' div.NS-dropdown__head.NS-label__input')
    __dropdown_users_pro_annual_NC = (By.CSS_SELECTOR, '#checker_pro_annual > div.plan_card__wrap > label >'
                                                       ' div > div.NS-dropdown__head.NS-label__input')
    __dropdown_users_max_boundle_annual_NC = (By.CSS_SELECTOR, '#checker_maxBundle_annual > div > label > div >'
                                                               ' div.NS-dropdown__head.NS-label__input')

    __2users_dropdown_users_starter_annual_NS = (By.CSS_SELECTOR, '#spider_starter_annual > div > label > div > div.'
                                                                  'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_2')

    __3users_dropdown_users_starter_annual_NS = (By.CSS_SELECTOR, '#spider_starter_annual > div > label > div > div.'
                                                                  'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_3')

    __4users_dropdown_users_starter_annual_NS = (By.CSS_SELECTOR, '#spider_starter_annual > div > label > div > div.'
                                                                  'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_4')

    __5users_dropdown_users_starter_annual_NS = (By.CSS_SELECTOR, '#spider_starter_annual > div > label > div > div.'
                                                                  'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_5')

    __10users_dropdown_users_starter_annual_NS = (By.CSS_SELECTOR, '#spider_starter_annual > div > label > div > div.'
                                                                   'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_10')

    __dropdown_users_basic_lifetime_NC = (By.CSS_SELECTOR, '#checker_basic_lifetime > div > label > div > div.'
                                                           'NS-dropdown__head.NS-label__input')

    __dropdown_users_starter_lifetime_NS = (By.CSS_SELECTOR, '#spider_starter_lifetime > div > label > div > div.'
                                                             'NS-dropdown__head.NS-label__input')

    __2users_dropdown_users_starter_lifetime_NS = (By.CSS_SELECTOR, '#spider_starter_lifetime > div > label > div > div.'
                                                                    'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_2')

    __3users_dropdown_users_starter_lifetime_NS = (By.CSS_SELECTOR, '#spider_starter_lifetime > div > label > div > div.'
                                                                    'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_3')

    __4users_dropdown_users_starter_lifetime_NS = (By.CSS_SELECTOR, '#spider_starter_lifetime > div > label > div > div.'
                                                                    'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_4')

    __5users_dropdown_users_starter_lifetime_NS = (By.CSS_SELECTOR, '#spider_starter_lifetime > div > label > div > div.'
                                                                    'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_5')

    __10users_dropdown_users_starter_lifetime_NS = (By.CSS_SELECTOR, '#spider_starter_lifetime > div > label > div > div.'
                                                                    'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_10')

    __2users_dropdown_users_basic_annual_NC = (By.CSS_SELECTOR, '#checker_basic_annual > div > label > div > div.'
                                                                'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_2')
    __3users_dropdown_users_basic_annual_NC = (By.CSS_SELECTOR, '#checker_basic_annual > div > label > div > div.'
                                                                'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_3')
    __4users_dropdown_users_basic_annual_NC = (By.CSS_SELECTOR, '#checker_basic_annual > div > label > div > div.'
                                                                'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_4')
    __5users_dropdown_users_basic_annual_NC = (By.CSS_SELECTOR, '#checker_basic_annual > div > label > div > div.'
                                                                'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_5')
    __10users_dropdown_users_basic_annual_NC = (By.CSS_SELECTOR, '#checker_basic_annual > div > label > div > div.'
                                                                 'NS-dropdown__list.open > ul > li.NS-dropdown__list__item.item_10')

    __2users_dropdown_users_basic_lifetime_NC = (By.CSS_SELECTOR, '#checker_basic_lifetime > div > label > div > div.'
                                                                  'NS-dropdown__list > ul > li.NS-dropdown__list__item.item_2')
    __3users_dropdown_users_basic_lifetime_NC = (By.CSS_SELECTOR, '#checker_basic_lifetime > div > label > div > div.'
                                                                  'NS-dropdown__list > ul > li.NS-dropdown__list__item.item_3')
    __4users_dropdown_users_basic_lifetime_NC = (By.CSS_SELECTOR, '#checker_basic_lifetime > div > label > div > div.'
                                                                  'NS-dropdown__list > ul > li.NS-dropdown__list__item.item_4')
    __5users_dropdown_users_basic_lifetime_NC = (By.CSS_SELECTOR, '#checker_basic_lifetime > div > label > div > div.'
                                                                  'NS-dropdown__list > ul > li.NS-dropdown__list__item.item_5')
    __10users_dropdown_users_basic_lifetime_NC = (By.CSS_SELECTOR, '#checker_basic_lifetime > div > label > div > div.'
                                                                   'NS-dropdown__list > ul > li.NS-dropdown__list__item.item_10')


    __logIn_in_popup = (By.XPATH, "//div[@class='login__regLink__item']")
    __email_input = (By.XPATH, "//input[@type='email']")
    __password_input = (By.XPATH, "//input[@type='password']")
    __login_button_popup = (By.XPATH, "//button[@class='NS-button NS-button__greenblue reg__next']")

    __free_download_in_header = (By.XPATH, '//span[@class="header-btn-holder"]//a[contains(@class, "auth_button")]')

    def is_title_of_cards_displayed(self):
        is_title_of_cards = self.__wait.until(EC.visibility_of_element_located(self.__title_of_cards))
        return is_title_of_cards.is_displayed()

    def click_product_NS(self):
        self._click(self.__tab_NS)
        return self

    def click_product_NC(self):
        self._click(self.__tab_NC)
        return self

    def click_button_mac(self):
        self._click(self.__button_mac)
        return self

    def click_button_windows(self):
        self._click(self.__button_windows)
        return self

    def is_planned_version_displayed(self):
        is_planned_version = self.__wait.until(EC.visibility_of_element_located(self.__planned_version))
        return is_planned_version.is_displayed()

    def is_check_mark_js_displayed(self):
        check_mark_js = self.__wait.until(EC.visibility_of_element_located(self.__check_mark_js))
        return check_mark_js.is_displayed()

    def click_download_in_header(self):
        self._click(self.__header_download_page)
        return ThankYouPurchasePage(self.driver)

    def is_tab_NS_displayed(self):
        is_NS_tab = self.__wait.until(EC.visibility_of_element_located(self.__tab_NS_active))
        return is_NS_tab.is_displayed()

    def is_tab_NC_displayed(self):
        is_NC_tab = self.__wait.until(EC.visibility_of_element_located(self.__tab_NC_active))
        return is_NC_tab.is_displayed()

    def click_radiobutton_lifetime(self):
        self._click(self.__radiobutton_lifetime)
        return self

    def click_radiobutton_annual(self):
        self._click(self.__radiobutton_annual)
        return self

    def is_annual_tariffs_displayed(self):
        is_annual_tariffs = self.__wait.until(EC.visibility_of_element_located(self.__description_tariffs_annual))
        return is_annual_tariffs.is_displayed()

    def is_lifetime_tariffs_displayed(self):
        is_lifetime_tariffs = self.__wait.until(EC.visibility_of_element_located(self.__description_tariffs_lifetime))
        return is_lifetime_tariffs.is_displayed()

    def is_radiobutton_lifetime_displayed(self):
        is_lifetime_radiobutton = self.__wait.until(EC.visibility_of_element_located(self.__radiobutton_lifetime))
        return is_lifetime_radiobutton.is_displayed()

    def is_radiobutton_annual_displayed(self):
        is_annual_radiobutton = self.__wait.until(EC.visibility_of_element_located(self.__radiobutton_annual))
        return is_annual_radiobutton.is_displayed()

    def is_straight_our_users_block_displayed(self):
        is_straight_our_users_block = self.__wait.until(
            EC.visibility_of_element_located(self.__straight_our_users_block))
        return is_straight_our_users_block.is_displayed()

    def is_frequently_asked_questions_block_displayed(self):
        is_frequently_asked_questions_block = self.__wait.until(
            EC.visibility_of_element_located(self.__frequently_asked_questions_block))
        return is_frequently_asked_questions_block.is_displayed()

    def is_block_have_questions_displayed(self):
        is_block_have_questions_displayed = self.__wait.until(
            EC.visibility_of_element_located(self.__have_questions_block))
        return is_block_have_questions_displayed.is_displayed()

    def is_block_need_help_displayed(self):
        is_block_need_help_displayed = self.__wait.until(EC.visibility_of_element_located(self.__need_help_block))
        return is_block_need_help_displayed.is_displayed()

    def is_block_try_NS_for_free_displayed(self):
        is_block_try_NS_for_free = self.__wait.until(EC.visibility_of_element_located(self.__try_for_free_block))
        return is_block_try_NS_for_free.is_displayed()

    def is_block_try_NC_for_free_displayed(self):
        is_block_try_NC_for_free = self.__wait.until(EC.visibility_of_element_located(self.__try_for_free_block))
        return is_block_try_NC_for_free.is_displayed()



    def is_logo_tab_NS_displayed(self):
        is_logo1_NS_displayed = self.__wait.until(EC.visibility_of_element_located(self.__logo1_NS))
        return is_logo1_NS_displayed.is_displayed()

    def is_logo_starter_NS_displayed(self):
        logo_starter_NS = self.__wait.until(EC.visibility_of_element_located(self.__logo_starter_NS))
        return logo_starter_NS.is_displayed()

    def is_logo_advanced_NS_displayed(self):
        logo_advanced_NS = self.__wait.until(EC.visibility_of_element_located(self.__logo_advanced_NS))
        return logo_advanced_NS.is_displayed()

    def is_logo_pro_boundle_NS_displayed(self):
        logo_pro_boundle_NS = self.__wait.until(EC.visibility_of_element_located(self.__logo_pro_boundle_NS))
        return logo_pro_boundle_NS.is_displayed()

    def is_logo_tab_NC_displayed(self):
        is_tab_NC_displayed = self.__wait.until(EC.visibility_of_element_located(self.__logo1_NC))
        return is_tab_NC_displayed.is_displayed()

    def is_logo_basic_NC_displayed(self):
        logo_basic_NC = self.__wait.until(EC.visibility_of_element_located(self.__logo_basic_NC))
        return logo_basic_NC.is_displayed()

    def is_logo_pro_NC_displayed(self):
        logo_pro_NC = self.__wait.until(EC.visibility_of_element_located(self.__logo_pro_NC))
        return logo_pro_NC.is_displayed()

    def is_logo_max_boundle_NC_displayed(self):
        logo_max_boundle_NC = self.__wait.until(EC.visibility_of_element_located(self.__logo_max_boundle_NC))
        return logo_max_boundle_NC.is_displayed()

    def click_button_buy_now_advanced_NS_unlogged(self):
        self._click(self.__button_buy_now_advanced_NS)
        return PopUpSignUpFirstPage(self.driver)

    def click_button_buy_now_starter_NS_unlogged(self):
        self._click(self.__button_buy_now_starter_NS)
        return PopUpSignUpFirstPage(self.driver)

    def click_button_buy_now_pro_boundle_NS_unlogged(self):
        self._click(self.__button_buy_now_pro_boundle_NS)
        return PopUpSignUpFirstPage(self.driver)

    def click_button_buy_now_pro_NC_unlogged(self):
        self._click(self.__button_buy_now_pro_NC)
        return PopUpSignUpFirstPage(self.driver)

    def click_button_buy_now_basic_NC_unlogged(self):
        self._click(self.__button_buy_now_basic_NC)
        return PopUpSignUpFirstPage(self.driver)

    def click_button_buy_now_max_boundle_NC_unlogged(self):
        self._click(self.__button_buy_now_max_boundle_NC)
        return PopUpSignUpFirstPage(self.driver)

    def is_die_we_recommended_displayed(self):
        die_we_recommended_displayed = self.__wait.until(EC.visibility_of_element_located(self.__die_we_recommended))
        return die_we_recommended_displayed.is_displayed()

    def get_price_starter_annual_NS(self):
        return self._get_text(self.__price_starter_annual_NS)

    def get_price_advanced_annual_NS(self):
        return self._get_text(self.__price_advanced_annual_NS)

    def get_price_pro_boundle_annual_NS(self):
        return self._get_text(self.__price_pro_boundle_annual_NS)

    def get_price_basic_annual_NC(self):
        return self._get_text(self.__price_basic_annual_NC)

    def get_price_pro_annual_NC(self):
        return self._get_text(self.__price_pro_annual_NC)

    def get_price_max_boundle_annual_NC(self):
        return self._get_text(self.__price_max_boundle_annual_NC)

    def get_price_starter_lifetime_NS(self):
        return self._get_text(self.__price_starter_lifetime_NS)

    def get_price_advanced_lifetime_NS(self):
        return self._get_text(self.__price_advanced_lifetime_NS)

    def get_price_pro_boundle_lifetime_NS(self):
        return self._get_text(self.__price_pro_boundle_lifetime_NS)

    def get_price_basic_lifetime_NC(self):
        return self._get_text(self.__price_basic_lifetime_NC)

    def get_price_pro_lifetime_NC(self):
        return self._get_text(self.__price_pro_lifetime_NC)

    def get_price_max_boundle_lifetime_NC(self):
        return self._get_text(self.__price_max_boundle_lifetime_NC)

    def _get_description_starter_annual(self):
        return self._get_text(self.__descriptionn_card_starter_annual)

    def _get_description_advanced_annual(self):
        return self._get_text(self.__descriptionn_card_advanced_annual)

    def _get_description_pro_boundle_annual(self):
        return self._get_text(self.__descriptionn_card_pro_boundle_annual)

    def _get_description_basic_annual(self):
        return self._get_text(self.__descriptionn_card_basic_annual)

    def _get_description_pro_annual(self):
        return self._get_text(self.__descriptionn_card_pro_annual)

    def _get_description_max_boundle_annual(self):
        return self._get_text(self.__descriptionn_card_max_boundle_annual)

    def _get_description_starter_lifetime(self):
        return self._get_text(self.__descriptionn_card_starter_lifetime)

    def _get_description_advanced_lifetime(self):
        return self._get_text(self.__descriptionn_card_advanced_lifetime)

    def _get_description_pro_boundle_lifetime(self):
        return self._get_text(self.__descriptionn_card_pro_boundle_lifetime)

    def _get_description_basic_lifetime(self):
        return self._get_text(self.__descriptionn_card_basic_lifetime)

    def _get_description_pro_lifetime(self):
        return self._get_text(self.__descriptionn_card_pro_lifetime)

    def _get_description_max_boundle_lifetime(self):
        return self._get_text(self.__descriptionn_card_max_boundle_lifetime)

    def _get_description_plan_pricing(self):
        return self._get_text(self.__descriptionn_card_plan_pricing)

    def click_open_dropdown_users_starter_annual_NS(self):
        self._click(self.__dropdown_users_starter_annual_NS)
        return self

    def click_2users_dropdown_users_starter_annual_NS(self):
        self._click(self.__2users_dropdown_users_starter_annual_NS)
        return self

    def click_3users_dropdown_users_starter_annual_NS(self):
        self._click(self.__3users_dropdown_users_starter_annual_NS)
        return self

    def click_4users_dropdown_users_starter_annual_NS(self):
        self._click(self.__4users_dropdown_users_starter_annual_NS)
        return self

    def click_5users_dropdown_users_starter_annual_NS(self):
        self._click(self.__5users_dropdown_users_starter_annual_NS)
        return self

    def click_10users_dropdown_users_starter_annual_NS(self):
        self._click(self.__10users_dropdown_users_starter_annual_NS)
        return self

    def _get_2users_price_NS(self):
        starter_price = self._get_text(self.__price_2users_starter_annual_NS)
        advanced_price = self._get_text(self.__price_2users_advanced_annual_NS)
        pro_bundle_price = self._get_text(self.__price_2users_pro_boundle_annual_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_3users_price_NS(self):
        starter_price = self._get_text(self.__price_3users_starter_annual_NS)
        advanced_price = self._get_text(self.__price_3users_advanced_annual_NS)
        pro_bundle_price = self._get_text(self.__price_3users_pro_boundle_annual_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_4users_price_NS(self):
        starter_price = self._get_text(self.__price_4users_starter_annual_NS)
        advanced_price = self._get_text(self.__price_4users_advanced_annual_NS)
        pro_bundle_price = self._get_text(self.__price_4users_pro_boundle_annual_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_5users_price_NS(self):
        starter_price = self._get_text(self.__price_5users_starter_annual_NS)
        advanced_price = self._get_text(self.__price_5users_advanced_annual_NS)
        pro_bundle_price = self._get_text(self.__price_5users_pro_boundle_annual_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_10users_price_NS(self):
        starter_price = self._get_text(self.__price_10users_starter_annual_NS)
        advanced_price = self._get_text(self.__price_10users_advanced_annual_NS)
        pro_bundle_price = self._get_text(self.__price_10users_pro_boundle_annual_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def click_open_dropdown_users_starter_lifetime_NS(self):
        self._click(self.__dropdown_users_starter_lifetime_NS)
        return self

    def click_open_dropdown_users_basic_lifetime_NC(self):
        self._click(self.__dropdown_users_basic_lifetime_NC)
        return self

    def click_open_dropdown_users_basic_annual_NC(self):
        self._click(self.__dropdown_users_basic_annual_NC)
        return self

    def click_2users_dropdown_users_starter_lifetime_NS(self):
        self._click(self.__2users_dropdown_users_starter_lifetime_NS)
        return self

    def click_3users_dropdown_users_starter_lifetime_NS(self):
        self._click(self.__3users_dropdown_users_starter_lifetime_NS)
        return self

    def click_4users_dropdown_users_starter_lifetime_NS(self):
        self._click(self.__4users_dropdown_users_starter_lifetime_NS)
        return self

    def click_5users_dropdown_users_starter_lifetime_NS(self):
        self._click(self.__5users_dropdown_users_starter_lifetime_NS)
        return self

    def click_10users_dropdown_users_starter_lifetime_NS(self):
        self._click(self.__10users_dropdown_users_starter_lifetime_NS)
        return self

    def click_2users_dropdown_users_basic_annual_NC(self):
        self._click(self.__2users_dropdown_users_basic_annual_NC)
        return self

    def click_3users_dropdown_users_basic_annual_NC(self):
        self._click(self.__3users_dropdown_users_basic_annual_NC)
        return self

    def click_4users_dropdown_users_basic_annual_NC(self):
        self._click(self.__4users_dropdown_users_basic_annual_NC)
        return self

    def click_5users_dropdown_users_basic_annual_NC(self):
        self._click(self.__5users_dropdown_users_basic_annual_NC)
        return self

    def click_10users_dropdown_users_basic_annual_NC(self):
        self._click(self.__10users_dropdown_users_basic_annual_NC)
        return self

    def _get_2users_price_lifetime_NS(self):
        starter_price = self._get_text(self.__price_2users_starter_lifetime_NS)
        advanced_price = self._get_text(self.__price_2users_advanced_lifetime_NS)
        pro_bundle_price = self._get_text(self.__price_2users_pro_boundle_lifetime_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_3users_price_lifetime_NS(self):
        starter_price = self._get_text(self.__price_3users_starter_lifetime_NS)
        advanced_price = self._get_text(self.__price_3users_advanced_lifetime_NS)
        pro_bundle_price = self._get_text(self.__price_3users_pro_boundle_lifetime_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_4users_price_lifetime_NS(self):
        starter_price = self._get_text(self.__price_4users_starter_lifetime_NS)
        advanced_price = self._get_text(self.__price_4users_advanced_lifetime_NS)
        pro_bundle_price = self._get_text(self.__price_4users_pro_boundle_lifetime_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_5users_price_lifetime_NS(self):
        starter_price = self._get_text(self.__price_5users_starter_lifetime_NS)
        advanced_price = self._get_text(self.__price_5users_advanced_lifetime_NS)
        pro_bundle_price = self._get_text(self.__price_5users_pro_boundle_lifetime_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_10users_price_lifetime_NS(self):
        starter_price = self._get_text(self.__price_10users_starter_lifetime_NS)
        advanced_price = self._get_text(self.__price_10users_advanced_lifetime_NS)
        pro_bundle_price = self._get_text(self.__price_10users_pro_boundle_lifetime_NS)
        return {
            'starter': starter_price,
            'advanced': advanced_price,
            'pro_bundle': pro_bundle_price
        }

    def _get_2users_price_annual_NC(self):
        starter_price = self._get_text(self.__price_2users_basic_annual_NC)
        advanced_price = self._get_text(self.__price_2users_pro_annual_NC)
        max_bundle_price = self._get_text(self.__price_2users_max_boundle_annual_NC)
        return {
            'basic': starter_price,
            'pro': advanced_price,
            'max_bundle': max_bundle_price
        }

    def _get_3users_price_annual_NC(self):
        starter_price = self._get_text(self.__price_3users_basic_annual_NC)
        advanced_price = self._get_text(self.__price_3users_pro_annual_NC)
        max_bundle_price = self._get_text(self.__price_3users_max_boundle_annual_NC)
        return {
            'basic': starter_price,
            'pro': advanced_price,
            'max_bundle': max_bundle_price
        }

    def _get_4users_price_annual_NC(self):
        starter_price = self._get_text(self.__price_4users_basic_annual_NC)
        advanced_price = self._get_text(self.__price_4users_pro_annual_NC)
        max_bundle_price = self._get_text(self.__price_4users_max_boundle_annual_NC)
        return {
            'basic': starter_price,
            'pro': advanced_price,
            'max_bundle': max_bundle_price
        }

    def _get_5users_price_annual_NC(self):
        starter_price = self._get_text(self.__price_5users_basic_annual_NC)
        advanced_price = self._get_text(self.__price_5users_pro_annual_NC)
        max_bundle_price = self._get_text(self.__price_5users_max_boundle_annual_NC)
        return {
            'basic': starter_price,
            'pro': advanced_price,
            'max_bundle': max_bundle_price
        }

    def _get_10users_price_annual_NC(self):
        starter_price = self._get_text(self.__price_10users_basic_annual_NC)
        advanced_price = self._get_text(self.__price_10users_pro_annual_NC)
        max_bundle_price = self._get_text(self.__price_10users_max_boundle_annual_NC)
        return {
            'basic': starter_price,
            'pro': advanced_price,
            'max_bundle': max_bundle_price
        }

    def click_2users_dropdown_users_basic_lifetime_NC(self):
        self._click(self.__2users_dropdown_users_basic_lifetime_NC)
        return self

    def click_3users_dropdown_users_basic_lifetime_NC(self):
        self._click(self.__3users_dropdown_users_basic_lifetime_NC)
        return self

    def click_4users_dropdown_users_basic_lifetime_NC(self):
        self._click(self.__4users_dropdown_users_basic_lifetime_NC)
        return self

    def click_5users_dropdown_users_basic_lifetime_NC(self):
        self._click(self.__5users_dropdown_users_basic_lifetime_NC)
        return self

    def click_10users_dropdown_users_basic_lifetime_NC(self):
        self._click(self.__10users_dropdown_users_basic_lifetime_NC)
        return self

    def _get_2users_price_lifetime_NC(self):
        basic_price = self._get_text(self.__price_2users_basic_lifetime_NC)
        pro_price = self._get_text(self.__price_2users_pro_lifetime_NC)
        max_bundle_price = self._get_text(self.__price_2users_max_boundle_lifetime_NC)
        return {
            'basic': basic_price,
            'pro': pro_price,
            'max_bundle': max_bundle_price
        }

    def _get_3users_price_lifetime_NC(self):
        basic_price = self._get_text(self.__price_3users_basic_lifetime_NC)
        pro_price = self._get_text(self.__price_3users_pro_lifetime_NC)
        max_bundle_price = self._get_text(self.__price_3users_max_boundle_lifetime_NC)
        return {
            'basic': basic_price,
            'pro': pro_price,
            'max_bundle': max_bundle_price
        }

    def _get_4users_price_lifetime_NC(self):
        basic_price = self._get_text(self.__price_4users_basic_lifetime_NC)
        pro_price = self._get_text(self.__price_4users_pro_lifetime_NC)
        max_bundle_price = self._get_text(self.__price_4users_max_boundle_lifetime_NC)
        return {
            'basic': basic_price,
            'pro': pro_price,
            'max_bundle': max_bundle_price
        }

    def _get_5users_price_lifetime_NC(self):
        basic_price = self._get_text(self.__price_5users_basic_lifetime_NC)
        pro_price = self._get_text(self.__price_5users_pro_lifetime_NC)
        max_bundle_price = self._get_text(self.__price_5users_max_boundle_lifetime_NC)
        return {
            'basic': basic_price,
            'pro': pro_price,
            'max_bundle': max_bundle_price
        }

    def _get_10users_price_lifetime_NC(self):
        basic_price = self._get_text(self.__price_10users_basic_lifetime_NC)
        pro_price = self._get_text(self.__price_10users_pro_lifetime_NC)
        max_bundle_price = self._get_text(self.__price_10users_max_boundle_lifetime_NC)
        return {
            'basic': basic_price,
            'pro': pro_price,
            'max_bundle': max_bundle_price
        }

    def click_button_buy_now_starter_NS_logged(self):
        self._click(self.__button_buy_now_starter_NS_logged)
        return Stripe(self.driver)

    def click_button_buy_now_advanced_NS_logged(self):
        self._click(self.__button_buy_now_advanced_NS_logged)
        return Stripe(self.driver)

    def click_button_buy_now_proboundle_NS_logged(self):
        self._click(self.__button_buy_now_pro_boundle_NS_logged)
        return Stripe(self.driver)

    def click_button_buy_now_basic_NC_logged(self):
        self._click(self.__button_buy_now_basic_NC_logged)
        return Stripe(self.driver)

    def click_button_buy_now_pro_NC_logged(self):
        self._click(self.__button_buy_now_pro_NC_logged)
        return Stripe(self.driver)

    def click_button_buy_now_maxboundle_NC_logged(self):
        self._click(self.__button_buy_now_max_boundle_NC_logged)
        return Stripe(self.driver)

    def click_button_buy_now_lifetime_starter_NS_logged(self):
        self._click(self.__button_buy_now_lifetime_starter_NS_logged)
        return Stripe(self.driver)

    def click_button_buy_now_lifetime_advanced_NS_logged(self):
        self._click(self.__button_buy_now_lifetime_advanced_NS_logged)
        return Stripe(self.driver)

    def click_button_buy_now_lifetime_proboundle_NS_logged(self):
        self._click(self.__button_buy_now_lifetime_pro_boundle_NS_logged)
        return Stripe(self.driver)

    def click_button_buy_now_lifetime_basic_NC_logged(self):
        self._click(self.__button_buy_now_lifetime_basic_NC_logged)
        return Stripe(self.driver)

    def click_button_buy_now_lifetime_pro_NC_logged(self):
        self._click(self.__button_buy_now_lifetime_pro_NC_logged)
        return Stripe(self.driver)

    def click_button_buy_now_lifetime_maxboundle_NC_logged(self):
        self._click(self.__button_buy_now_lifetime_max_boundle_NC_logged)
        return Stripe(self.driver)

    def click_login_in_header(self):
        self._click(self.__log_in_header)
        return PopUpLogin(self.driver)

    def get_price_advanced_annual_NS_in_stripe(self):
        return self._get_text(self.__price_advanced_annual_NS)

    def get_price_pro_boundle_annual_NS_in_stripe(self):
        return self._get_text(self.__price_pro_boundle_annual_NS)

    def get_price_basic_annual_NC_in_stripe(self):
        return self._get_text(self.__price_basic_annual_NC)

    def get_price_pro_annual_NC_in_stripe(self):
        return self._get_text(self.__price_pro_annual_NC)

    def get_price_max_boundle_annual_NC_in_stripe(self):
        return self._get_text(self.__price_max_boundle_annual_NC)

    def click_free_download_in_header(self):
        self._click(self.__free_download_in_header)
