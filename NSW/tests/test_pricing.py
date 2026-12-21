import pytest
import requests

import NSW.environments.URLs as URLs
import NSW.environments.pricing_env as login_env
from NSW.environments import pricing_env
from NSW.helpers.scrolling_helper import ScrollingHelper
import time

from NSW.page_objects import ucp_licenses


@pytest.mark.pricing
@pytest.mark.regression
class TestPricing:
    def test_pricing_url(self, open_pricing_page):
        pricing_page = open_pricing_page
        assert pricing_page._get_current_url() == URLs.PRICING_URL, 'url is incorrect'

    def test_pricing_title(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        title = pricing_page._get_title()
        assert title == pricing_env.PRICING_TITLE, 'wrong title'

    def test_pricing_description(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        description = pricing_page._get_description()
        assert description == pricing_env.PRICING_DESCRIPTION, 'wrong description'

    def test_title_cards(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        assert pricing_page.is_title_of_cards_displayed(), "Wring title"

    def test_correct_description_cards_annual_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        description_starter_annual = pricing_page._get_description_starter_annual()
        description_advanced_annual = pricing_page._get_description_advanced_annual()
        description_pro_boundle_annual = pricing_page._get_description_pro_boundle_annual()
        assert description_starter_annual == pricing_env.DESCRIPTION_CARD_STARTER, 'wrong description'
        assert description_advanced_annual == pricing_env.DESCRIPTION_CARD_ADVANCED, 'wrong description'
        assert description_pro_boundle_annual == pricing_env.DESCRIPTION_CARD_PRO_BOUNDLE, 'wrong description'

    def test_correct_description_cards_annual_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC()
        description_basic_annual = pricing_page._get_description_basic_annual()
        description_pro_annual = pricing_page._get_description_pro_annual()
        description_max_boundle_annual = pricing_page._get_description_max_boundle_annual()
        assert description_basic_annual == pricing_env.DESCRIPTION_CARD_BASIC, 'wrong description'
        assert description_pro_annual == pricing_env.DESCRIPTION_CARD_PRO, 'wrong description'
        assert description_max_boundle_annual == pricing_env.DESCRIPTION_CARD_MAX_BOUNDLE, 'wrong description'

    def test_correct_description_cards_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime()
        description_starter_lifetime = pricing_page._get_description_starter_lifetime()
        description_advanced_lifetime = pricing_page._get_description_advanced_lifetime()
        description_pro_boundle_lifetime = pricing_page._get_description_pro_boundle_lifetime()
        assert description_starter_lifetime == pricing_env.DESCRIPTION_CARD_STARTER, 'wrong description'
        assert description_advanced_lifetime == pricing_env.DESCRIPTION_CARD_ADVANCED, 'wrong description'
        assert description_pro_boundle_lifetime == pricing_env.DESCRIPTION_CARD_PRO_BOUNDLE, 'wrong description'

    def test_description_plans_pricing(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        description_plans_pricing_annual_NS = pricing_page._get_description_plan_pricing()
        description_plans_pricing_lifetime_NS = pricing_page.click_radiobutton_lifetime()._get_description_plan_pricing()
        description_plans_pricing_annual_NC = pricing_page.click_product_NC()._get_description_plan_pricing()
        description_plans_pricing_lifetime_NC = pricing_page.click_radiobutton_lifetime()._get_description_plan_pricing()
        assert description_plans_pricing_annual_NS == pricing_env.DESCRIPTION_PLANS_PRICING, 'wrong description'
        assert description_plans_pricing_lifetime_NS == pricing_env.DESCRIPTION_PLANS_PRICING, 'wrong description'
        assert description_plans_pricing_annual_NC == pricing_env.DESCRIPTION_PLANS_PRICING, 'wrong description'
        assert description_plans_pricing_lifetime_NC == pricing_env.DESCRIPTION_PLANS_PRICING, 'wrong description'

    def test_correct_description_cards_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_radiobutton_lifetime()
        description_basic_lifetime = pricing_page._get_description_basic_lifetime()
        description_pro_lifetime = pricing_page._get_description_pro_lifetime()
        description_max_boundle_lifetime = pricing_page._get_description_max_boundle_lifetime()
        assert description_basic_lifetime == pricing_env.DESCRIPTION_CARD_BASIC, 'wrong description'
        assert description_pro_lifetime == pricing_env.DESCRIPTION_CARD_PRO, 'wrong description'
        assert description_max_boundle_lifetime == pricing_env.DESCRIPTION_CARD_MAX_BOUNDLE, 'wrong description'

    def test_open_download_page(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page
        download_page = pricing_page.click_download_in_header()
        assert download_page.is_h1_download_page_displayed(), 'Download page not displayed'

    def test_change_product_to_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        product_NC = pricing_page.click_product_NC()
        assert product_NC.is_tab_NC_displayed(), 'NC not displayed'

    def test_product_to_NS_default(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        product_NS = pricing_page
        assert product_NS.is_tab_NS_displayed(), 'Is not Default NS on pricing'

    def test_change_product_to_NC_than_back_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        product_NS = pricing_page.click_product_NC().click_product_NS()
        assert product_NS.is_tab_NS_displayed(), 'NC not displayed'

    def test_radiobutton_annual_default_NS(self, open_pricing_page, env):
        radiobutton_annual_NS = open_pricing_page
        assert radiobutton_annual_NS.is_radiobutton_annual_displayed(), 'Is not Default annual radiobutton displayed'

    def test_change_radiobutton_to_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        radiobutton_annual_NS = pricing_page.click_radiobutton_lifetime()
        assert radiobutton_annual_NS.is_radiobutton_lifetime_displayed(), 'Lifetime radiobutton not displayed'

    def test_change_radiobutton_to_lifetime_NS_than_back_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        radiobutton_lifetime_NS = pricing_page.click_radiobutton_lifetime().click_radiobutton_annual()
        assert radiobutton_lifetime_NS.is_radiobutton_annual_displayed(), 'Annual radiobutton not displayed'

    def test_show_tariffs_annual_default_NS(self, open_pricing_page, env):
        tariffs_annual_default_NS = open_pricing_page
        assert tariffs_annual_default_NS.is_annual_tariffs_displayed(), 'Annual tariffs not displayed'

    def test_show_tariffs_lifetime_NS_to_change_radiobutton_lifetime(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        tariffs_lifetime_NS = pricing_page.click_radiobutton_lifetime()
        assert tariffs_lifetime_NS.is_lifetime_tariffs_displayed(), 'lifetime tariffs not displayed'

    def test_radiobutton_annual_default_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        radiobutton_annual_default_NC = pricing_page.click_product_NC()
        assert radiobutton_annual_default_NC.is_radiobutton_annual_displayed(), 'Annual radiobutton not displayed'

    def test_change_radiobutton_to_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        radiobutton_lifetime_NC = pricing_page.click_product_NC().click_radiobutton_lifetime()
        assert radiobutton_lifetime_NC.is_radiobutton_lifetime_displayed(), 'Lifetime radiobutton not displayed'

    def test_show_tariffs_annual_default_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        tariffs_annual_default_NC = pricing_page.click_product_NC()
        assert tariffs_annual_default_NC.is_annual_tariffs_displayed(), 'Annual tariffs not displayed'

    def test_show_tariffs_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        tariffs_lifetime_NC = pricing_page.click_product_NC().click_radiobutton_lifetime()
        assert tariffs_lifetime_NC.is_lifetime_tariffs_displayed(), 'Lifetime tariffs not displayed'

    def test_check_block_frequently_asked_questions(self, open_pricing_page, env):
        pricing_page_frequently_asked = open_pricing_page
        scrolling_helper = ScrollingHelper(pricing_page_frequently_asked.driver)
        scrolling_helper.scroll_vertically(2750)
        assert pricing_page_frequently_asked.is_frequently_asked_questions_block_displayed(), 'Block frequently not displayed'

    # выпилили этот блок
    # def test_check_block_have_questions(self, open_pricing_page, env):
    #     pricing_page_have_questions = open_pricing_page
    #     scrolling_helper = ScrollingHelper(pricing_page_have_questions.driver)
    #     scrolling_helper.scroll_vertically(3300)
    #     assert pricing_page_have_questions.is_block_have_questions_displayed(), 'Block have questions not displayed'

    def test_check_block_straight_of_our_users(self, open_pricing_page, env):
        pricing_page_straight_of_our_users = open_pricing_page
        scrolling_helper = ScrollingHelper(pricing_page_straight_of_our_users.driver)
        scrolling_helper.scroll_vertically(4400)
        assert pricing_page_straight_of_our_users.is_straight_our_users_block_displayed(), 'Block straight our users not displayed'

    def test_check_block_need_help(self, open_pricing_page, env):
        pricing_page_need_help = open_pricing_page
        scrolling_helper = ScrollingHelper(pricing_page_need_help.driver)
        scrolling_helper.scroll_vertically(6400)
        assert pricing_page_need_help.is_block_need_help_displayed(), 'Block need help not displayed'

    def test_check_block_try_NS_for_free(self, open_pricing_page, env):
        pricing_page_try_NS_for_free = open_pricing_page
        scrolling_helper = ScrollingHelper(pricing_page_try_NS_for_free.driver)
        scrolling_helper.scroll_vertically(6400)
        assert pricing_page_try_NS_for_free.is_block_try_NS_for_free_displayed(), 'Block need help not displayed'

    def test_check_block_try_NC_for_free(self, open_pricing_page, env):
        pricing_page_try_NC_for_free = open_pricing_page.click_product_NC()
        scrolling_helper = ScrollingHelper(pricing_page_try_NC_for_free.driver)
        scrolling_helper.scroll_vertically(6400)
        assert pricing_page_try_NC_for_free.is_block_try_NS_for_free_displayed(), 'Block need help not displayed'

    # добавить id, задача у ШУ
    # def test_check_logos_NS(self, open_pricing_page, env):
    #     pricing_page = open_pricing_page
    #     assert pricing_page.is_logo_tab_NS_displayed(), "Logo for tab NS is not displayed"
    #     assert pricing_page.is_logo_starter_NS_displayed(), "Logo for Starter NS package is not displayed"
    #     assert pricing_page.is_logo_advanced_NS_displayed(), "Logo for Advanced NS package is not displayed"
    #     assert pricing_page.is_logo_pro_boundle_NS_displayed(), "Logo for Pro Bundle NS package is not displayed"

    # добавить id, задача у ШУ
    # def test_check_logos_NC(self, open_pricing_page, env):
    #     pricing_page = open_pricing_page
    #     pricing_page.click_product_NC()
    #     assert pricing_page.is_logo_tab_NC_displayed(), "Logo for tab NC is not displayed"
    #     assert pricing_page.is_logo_basic_NC_displayed(), "Logo for Basic NC package is not displayed"
    #     assert pricing_page.is_logo_pro_NC_displayed(), "Logo for Pro NC package is not displayed"
    #     assert pricing_page.is_logo_max_boundle_NC_displayed(), "Logo for Max Bundle NS package is not displayed"

    def test_die_we_recommended_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        assert pricing_page.is_die_we_recommended_displayed(), 'Die not displayed'

    def test_die_we_recommended_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC()
        assert pricing_page.is_die_we_recommended_displayed(), 'Die not displayed'

    def test_correct_price_annual_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        price_starter = pricing_page.get_price_starter_annual_NS()
        price_advanced = pricing_page.get_price_advanced_annual_NS()
        price_pro_boundle = pricing_page.get_price_pro_boundle_annual_NS()
        assert price_starter == pricing_env.PRICING_STARTER_NS, 'Price Starter not right'
        assert price_advanced == pricing_env.PRICING_ADVANCED_NS, 'Price Advanced not right'
        assert price_pro_boundle == pricing_env.PRICING_PRO_BOUNDLE_NS, 'Price Pro Boundle not right'

    def test_correct_price_annual_NС(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC()
        price_basic = pricing_page.get_price_basic_annual_NC()
        price_pro = pricing_page.get_price_pro_annual_NC()
        price_max_boundle = pricing_page.get_price_max_boundle_annual_NC()
        assert price_basic == pricing_env.PRICING_BASIC_NC, 'Price Starter not right'
        assert price_pro == pricing_env.PRICING_PRO_NC, 'Price Advanced not right'
        assert price_max_boundle == pricing_env.PRICING_MAX_BOUNDLE_NC, 'Price Pro Boundle not right'

    def test_correct_price_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime()
        price_starter = pricing_page.get_price_starter_lifetime_NS()
        price_advanced = pricing_page.get_price_advanced_lifetime_NS()
        price_pro_boundle = pricing_page.get_price_pro_boundle_lifetime_NS()
        assert price_starter == pricing_env.PRICING_STARTER_LIFETIME_NS, 'Price Starter not right'
        assert price_advanced == pricing_env.PRICING_ADVANCED_LIFETIME_NS, 'Price Advanced not right'
        assert price_pro_boundle == pricing_env.PRICING_PRO_BOUNDLE_LIFETIME_NS, 'Price Pro Boundle not right'

    def test_correct_price_lifetime_NС(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_radiobutton_lifetime()
        price_basic = pricing_page.get_price_basic_lifetime_NC()
        price_pro = pricing_page.get_price_pro_lifetime_NC()
        price_max_boundle = pricing_page.get_price_max_boundle_lifetime_NC()
        assert price_basic == pricing_env.PRICING_BASIC_LIFETIME_NC, 'Price Starter not right'
        assert price_pro == pricing_env.PRICING_PRO_LIFETIME_NC, 'Price Advanced not right'
        assert price_max_boundle == pricing_env.PRICING_MAX_BOUNDLE_LIFETIME_NC, 'Price Pro Boundle not right'

    def test_check_click_button_buy_now_starter_NS_unlogged(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        popup_signup = pricing_page.click_button_buy_now_starter_NS_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    def test_check_click_button_buy_now_advanced_NS_unlogged(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        popup_signup = pricing_page.click_button_buy_now_advanced_NS_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    def test_check_click_button_buy_now_pro_boundle_NS_unlogged(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        popup_signup = pricing_page.click_button_buy_now_pro_boundle_NS_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    def test_check_click_button_buy_now_basic_NC_unlogged(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        popup_signup = pricing_page.click_product_NC().click_button_buy_now_basic_NC_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    def test_check_click_button_buy_now_pro_NC_unlogged(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        popup_signup = pricing_page.click_product_NC().click_button_buy_now_pro_NC_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    def test_check_click_button_buy_now_max_NC_unlogged(self, open_pricing_page, env):
        pricing_page = open_pricing_page
        popup_signup = pricing_page.click_product_NC().click_button_buy_now_max_boundle_NC_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    def test_change_2users_dropdown_starter_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_open_dropdown_users_starter_annual_NS(). \
            click_2users_dropdown_users_starter_annual_NS()
        price_2users = pricing_page._get_2users_price_NS()
        # time.sleep(5)
        assert price_2users == {
            'starter': pricing_env.PRICING_2USERS_STARTER_NS,
            'advanced': pricing_env.PRICING_2USERS_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_2USERS_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_3users_dropdown_starter_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_open_dropdown_users_starter_annual_NS(). \
            click_3users_dropdown_users_starter_annual_NS()
        price_3users = pricing_page._get_3users_price_NS()
        # time.sleep(5)
        assert price_3users == {
            'starter': pricing_env.PRICING_3USERS_STARTER_NS,
            'advanced': pricing_env.PRICING_3USERS_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_3USERS_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_4users_dropdown_starter_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_open_dropdown_users_starter_annual_NS(). \
            click_4users_dropdown_users_starter_annual_NS()
        price_4users = pricing_page._get_4users_price_NS()
        time.sleep(5)
        assert price_4users == {
            'starter': pricing_env.PRICING_4USERS_STARTER_NS,
            'advanced': pricing_env.PRICING_4USERS_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_4USERS_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_5users_dropdown_starter_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_open_dropdown_users_starter_annual_NS(). \
            click_5users_dropdown_users_starter_annual_NS()
        price_5users = pricing_page._get_5users_price_NS()
        time.sleep(5)
        assert price_5users == {
            'starter': pricing_env.PRICING_5USERS_STARTER_NS,
            'advanced': pricing_env.PRICING_5USERS_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_5USERS_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_10users_dropdown_starter_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_open_dropdown_users_starter_annual_NS(). \
            click_10users_dropdown_users_starter_annual_NS()
        price_10users = pricing_page._get_10users_price_NS()
        time.sleep(5)
        assert price_10users == {
            'starter': pricing_env.PRICING_10USERS_STARTER_NS,
            'advanced': pricing_env.PRICING_10USERS_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_10USERS_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_2users_dropdown_starter_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_open_dropdown_users_starter_lifetime_NS(). \
            click_2users_dropdown_users_starter_lifetime_NS()
        time.sleep(5)
        price_2users_lifetime = pricing_page._get_2users_price_lifetime_NS()
        # time.sleep(5)
        assert price_2users_lifetime == {
            'starter': pricing_env.PRICING_2USERS_LIFETIME_STARTER_NS,
            'advanced': pricing_env.PRICING_2USERS_LIFETIME_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_2USERS_LIFETIME_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_3users_dropdown_starter_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_open_dropdown_users_starter_lifetime_NS(). \
            click_3users_dropdown_users_starter_lifetime_NS()
        price_3users_lifetime = pricing_page._get_3users_price_lifetime_NS()
        assert price_3users_lifetime == {
            'starter': pricing_env.PRICING_3USERS_LIFETIME_STARTER_NS,
            'advanced': pricing_env.PRICING_3USERS_LIFETIME_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_3USERS_LIFETIME_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_4users_dropdown_starter_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_open_dropdown_users_starter_lifetime_NS(). \
            click_4users_dropdown_users_starter_lifetime_NS()
        price_4users_lifetime = pricing_page._get_4users_price_lifetime_NS()
        assert price_4users_lifetime == {
            'starter': pricing_env.PRICING_4USERS_LIFETIME_STARTER_NS,
            'advanced': pricing_env.PRICING_4USERS_LIFETIME_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_4USERS_LIFETIME_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_5users_dropdown_starter_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_open_dropdown_users_starter_lifetime_NS(). \
            click_5users_dropdown_users_starter_lifetime_NS()
        price_5users_lifetime = pricing_page._get_5users_price_lifetime_NS()
        assert price_5users_lifetime == {
            'starter': pricing_env.PRICING_5USERS_LIFETIME_STARTER_NS,
            'advanced': pricing_env.PRICING_5USERS_LIFETIME_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_5USERS_LIFETIME_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_10users_dropdown_starter_lifetime_NS(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_open_dropdown_users_starter_lifetime_NS(). \
            click_10users_dropdown_users_starter_lifetime_NS()
        price_10users_lifetime = pricing_page._get_10users_price_lifetime_NS()
        assert price_10users_lifetime == {
            'starter': pricing_env.PRICING_10USERS_LIFETIME_STARTER_NS,
            'advanced': pricing_env.PRICING_10USERS_LIFETIME_ADVANCED_NS,
            'pro_bundle': pricing_env.PRICING_10USERS_LIFETIME_PRO_BOUNDLE_NS
        }, 'Price not right'

    def test_change_2users_dropdown_basic_annual_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_open_dropdown_users_basic_annual_NC(). \
            click_2users_dropdown_users_basic_annual_NC()
        price_2users = pricing_page._get_2users_price_annual_NC()
        time.sleep(2)
        assert price_2users == {
            'basic': pricing_env.PRICING_2USERS_BASIC_NC,
            'pro': pricing_env.PRICING_2USERS_PRO_NC,
            'max_bundle': pricing_env.PRICING_2USERS_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_3users_dropdown_basic_annual_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_open_dropdown_users_basic_annual_NC(). \
            click_3users_dropdown_users_basic_annual_NC()
        price_3users = pricing_page._get_3users_price_annual_NC()
        time.sleep(2)
        assert price_3users == {
            'basic': pricing_env.PRICING_3USERS_BASIC_NC,
            'pro': pricing_env.PRICING_3USERS_PRO_NC,
            'max_bundle': pricing_env.PRICING_3USERS_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_4users_dropdown_basic_annual_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_open_dropdown_users_basic_annual_NC(). \
            click_4users_dropdown_users_basic_annual_NC()
        price_4users = pricing_page._get_4users_price_annual_NC()
        time.sleep(2)
        assert price_4users == {
            'basic': pricing_env.PRICING_4USERS_BASIC_NC,
            'pro': pricing_env.PRICING_4USERS_PRO_NC,
            'max_bundle': pricing_env.PRICING_4USERS_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_5users_dropdown_basic_annual_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_open_dropdown_users_basic_annual_NC(). \
            click_5users_dropdown_users_basic_annual_NC()
        price_5users = pricing_page._get_5users_price_annual_NC()
        time.sleep(2)
        assert price_5users == {
            'basic': pricing_env.PRICING_5USERS_BASIC_NC,
            'pro': pricing_env.PRICING_5USERS_PRO_NC,
            'max_bundle': pricing_env.PRICING_5USERS_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_10users_dropdown_basic_annual_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_open_dropdown_users_basic_annual_NC(). \
            click_10users_dropdown_users_basic_annual_NC()
        price_10users = pricing_page._get_10users_price_annual_NC()
        time.sleep(2)
        assert price_10users == {
            'basic': pricing_env.PRICING_10USERS_BASIC_NC,
            'pro': pricing_env.PRICING_10USERS_PRO_NC,
            'max_bundle': pricing_env.PRICING_10USERS_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_2users_dropdown_basic_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_radiobutton_lifetime(). \
            click_open_dropdown_users_basic_lifetime_NC().click_2users_dropdown_users_basic_lifetime_NC()
        price_2users_lifetime = pricing_page._get_2users_price_lifetime_NC()
        assert price_2users_lifetime == {
            'basic': pricing_env.PRICING_2USERS_LIFETIME_BASIC_NC,
            'pro': pricing_env.PRICING_2USERS_LIFETIME_PRO_NC,
            'max_bundle': pricing_env.PRICING_2USERS_LIFETIME_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_3users_dropdown_basic_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_radiobutton_lifetime(). \
            click_open_dropdown_users_basic_lifetime_NC().click_3users_dropdown_users_basic_lifetime_NC()
        price_3users_lifetime = pricing_page._get_3users_price_lifetime_NC()
        assert price_3users_lifetime == {
            'basic': pricing_env.PRICING_3USERS_LIFETIME_BASIC_NC,
            'pro': pricing_env.PRICING_3USERS_LIFETIME_PRO_NC,
            'max_bundle': pricing_env.PRICING_3USERS_LIFETIME_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_4users_dropdown_basic_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_radiobutton_lifetime(). \
            click_open_dropdown_users_basic_lifetime_NC().click_4users_dropdown_users_basic_lifetime_NC()
        price_4users_lifetime = pricing_page._get_4users_price_lifetime_NC()
        assert price_4users_lifetime == {
            'basic': pricing_env.PRICING_4USERS_LIFETIME_BASIC_NC,
            'pro': pricing_env.PRICING_4USERS_LIFETIME_PRO_NC,
            'max_bundle': pricing_env.PRICING_4USERS_LIFETIME_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_5users_dropdown_basic_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_radiobutton_lifetime(). \
            click_open_dropdown_users_basic_lifetime_NC().click_5users_dropdown_users_basic_lifetime_NC()
        price_5users_lifetime = pricing_page._get_5users_price_lifetime_NC()
        assert price_5users_lifetime == {
            'basic': pricing_env.PRICING_5USERS_LIFETIME_BASIC_NC,
            'pro': pricing_env.PRICING_5USERS_LIFETIME_PRO_NC,
            'max_bundle': pricing_env.PRICING_5USERS_LIFETIME_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_change_10users_dropdown_basic_lifetime_NC(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_radiobutton_lifetime(). \
            click_open_dropdown_users_basic_lifetime_NC().click_10users_dropdown_users_basic_lifetime_NC()
        price_10users_lifetime = pricing_page._get_10users_price_lifetime_NC()
        assert price_10users_lifetime == {
            'basic': pricing_env.PRICING_10USERS_LIFETIME_BASIC_NC,
            'pro': pricing_env.PRICING_10USERS_LIFETIME_PRO_NC,
            'max_bundle': pricing_env.PRICING_10USERS_LIFETIME_MAX_BOUNDLE_NC
        }, 'Price not right'

    def test_click_buy_now_starter_unlogged_login_and_buy_tariff(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_starter_NS_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'
        time.sleep(5)

    def test_click_buy_now_advanced_unlogged_login_and_buy_tariff(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_advanced_NS_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    def test_click_buy_now_proboundle_unlogged_login_and_buy_tariff(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_pro_boundle_NS_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    def test_click_buy_now_basic_unlogged_login_and_buy_tariff(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_basic_NC_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    def test_click_buy_now_pro_unlogged_login_and_buy_tariff(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_pro_NC_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    def test_click_buy_now_maxboundle_unlogged_login_and_buy_tariff(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_max_boundle_NC_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    def test_correct_price_starter_annual_NS_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_starter_NS_logged()
        price_starter = pricing_page.get_price_starter_annual_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_STARTER_NS_IN_STRIPE, 'Price Starter not right'

    def test_correct_price_annual_advanced_NS_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_advanced_NS_logged()
        price_advanced = pricing_page.get_price_advanced_annual_NS_in_stripe()
        assert price_advanced == pricing_env.PRICING_ADVANCED_NS_IN_STRIPE, 'Price Advanced not right'

    def test_correct_price_annual_proboundle_NS_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_proboundle_NS_logged()
        price_starter = pricing_page.get_price_pro_boundle_annual_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_PRO_BOUNDLE_NS_IN_STRIPE, 'Price Proboundle not right'

    def test_correct_price_basic_annual_NC_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_basic_NC_logged()
        price_basic = pricing_page.get_price_basic_annual_NC_in_stripe()
        assert price_basic == pricing_env.PRICING_BASIC_NC_IN_STRIPE, 'Price Basic not right'

    def test_correct_price_annual_pro_NC_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_pro_NC_logged()
        price_pro = pricing_page.get_price_pro_annual_NC_in_stripe()
        assert price_pro == pricing_env.PRICING_PRO_NC_IN_STRIPE, 'Price Pro not right'

    def test_correct_price_annual_maxboundle_NC_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_maxboundle_NC_logged()
        price_maxboundle = pricing_page.get_price_max_boundle_annual_NC_in_stripe()
        assert price_maxboundle == pricing_env.PRICING_MAX_BOUNDLE_NC_IN_STRIPE, 'Price Maxboundle not right'

    def test_correct_price_starter_lifetime_NS_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_button_buy_now_lifetime_starter_NS_logged()
        price_starter = pricing_page.get_price_starter_lifetime_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_STARTER_LIFETIME_NS_IN_STRIPE, 'Price Starter not right'

    def test_correct_price_lifetime_advanced_NS_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_button_buy_now_lifetime_advanced_NS_logged()
        price_advanced = pricing_page.get_price_advanced_lifetime_NS_in_stripe()
        assert price_advanced == pricing_env.PRICING_ADVANCED_LIFETIME_NS_IN_STRIPE, 'Price Advanced not right'

    def test_correct_price_lifetime_proboundle_NS_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_button_buy_now_lifetime_proboundle_NS_logged()
        price_starter = pricing_page.get_price_pro_boundle_lifetime_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_PRO_BOUNDLE_LIFETIME_NS_IN_STRIPE, 'Price Proboundle not right'

    def test_correct_price_basic_lifetime_NC_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_product_NC().click_button_buy_now_lifetime_basic_NC_logged()
        price_basic = pricing_page.get_price_basic_lifetime_NC_in_stripe()
        assert price_basic == pricing_env.PRICING_BASIC_LIFETIME_NC_IN_STRIPE, 'Price Basic not right'

    def test_correct_price_lifetime_pro_NC_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_product_NC().click_button_buy_now_lifetime_pro_NC_logged()
        price_pro = pricing_page.get_price_pro_lifetime_NC_in_stripe()
        assert price_pro == pricing_env.PRICING_PRO_LIFETIME_NC_IN_STRIPE, 'Price Pro not right'

    def test_correct_price_lifetime_maxboundle_NC_in_stripe(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_product_NC().click_button_buy_now_lifetime_maxboundle_NC_logged()
        price_maxboundle = pricing_page.get_price_max_boundle_lifetime_NC_in_stripe()
        assert price_maxboundle == pricing_env.PRICING_MAX_BOUNDLE_LIFETIME_NC_IN_STRIPE, 'Price Maxboundle not right'

    def test_access_license_annual_starter_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_starter_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_starter_license_displayed(), 'Starter license not displayed'

    def test_access_license_annual_advanced_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_advanced_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_advanced_license_displayed(), 'Advanced license not displayed'

    def test_access_license_annual_proboundle_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_proboundle_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_pro_NS_license_displayed(), 'Pro license not displayed'
        assert ucp_licences.is_basic_NC_license_displayed(), 'Basic license not displayed'

    def test_access_license_annual_basic_NC_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_basic_NC_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown(). \
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_basic_NC_license_displayed(), 'Starter license not displayed'

    def test_access_license_annual_pro_NC_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_pro_NC_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown(). \
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_pro_NC_license_displayed(), 'Pro license not displayed'

    def test_access_license_annual_maxboundle_NC_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_maxboundle_NC_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown(). \
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_pro_NS_license_displayed(), 'Pro license not displayed'
        assert ucp_licences.is_pro_NC_license_displayed(), 'Basic license not displayed'

    def test_subscription_die_annual_starter_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_starter_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_starter_plan_subscription_displayed(), 'Starter plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    def test_subscription_die_annual_advanced_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_advanced_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_advanced_plan_subscription_displayed(), 'Advanced plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    def test_subscription_die_annual_proboundle_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_buy_now_proboundle_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_proboundle_NS_plan_subscription_displayed(), 'Proboundle plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    def test_subscription_die_annual_basic_NC_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_basic_NC_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_basic_plan_subscription_displayed(), 'Basic plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    def test_subscription_die_annual_pro_NC_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_pro_NC_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_pro_plan_NC_subscription_displayed(), 'Pro plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    def test_subscription_die_annual_maxboundle_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_product_NC().click_button_buy_now_maxboundle_NC_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_maxboundle_NC_plan_subscription_displayed(), 'Max boundle plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    @pytest.mark.mac
    def test_change_dropdown_mac(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac()
        assert pricing_page.is_planned_version_displayed(), 'Planned version not displayed'

    @pytest.mark.mac
    def test_change_dropdown_mac_than_to_windows(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_windows()
        assert pricing_page.is_check_mark_js_displayed(), 'Check mark on js not displayed'

    @pytest.mark.mac
    def test_change_dropdown_mac_in_lifetime(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_button_mac()
        assert pricing_page.is_planned_version_displayed(), 'Planned version not displayed'

    @pytest.mark.mac
    def test_check_click_button_buy_now_starter_NS_unlogged_in_mac(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac()
        popup_signup = pricing_page.click_button_buy_now_starter_NS_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    @pytest.mark.mac
    def test_check_click_button_buy_now_advanced_NS_unlogged_in_mac(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac()
        popup_signup = pricing_page.click_button_buy_now_advanced_NS_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    @pytest.mark.mac
    def test_check_click_button_buy_now_pro_boundle_NS_unlogged_in_mac(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac()
        popup_signup = pricing_page.click_button_buy_now_pro_boundle_NS_unlogged()
        assert popup_signup.is_popup_signup_displayed(), 'Not open popup'

    @pytest.mark.mac
    def test_click_buy_now_starter_unlogged_login_and_buy_tariff_in_mac(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_starter_NS_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    @pytest.mark.mac
    def test_click_buy_now_advanced_unlogged_login_and_buy_tariff_in_mac(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_advanced_NS_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    @pytest.mark.mac
    def test_click_buy_now_proboundle_unlogged_login_and_buy_tariff_in_mac(self, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_pro_boundle_NS_unlogged().\
            click_login_button_in_signup_popup().set_email(env.email_buy).set_password(env.password_buy).\
            click_login_button_to_go_to_stripe()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        assert pricing_page.is_purchase_page_displayed(), 'TYP not displayed'

    @pytest.mark.mac
    def test_correct_price_starter_annual_NS_in_stripe_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_starter_NS_logged()
        price_starter = pricing_page.get_price_starter_annual_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_STARTER_NS_IN_STRIPE, 'Price Starter not right'

    @pytest.mark.mac
    def test_correct_price_annual_advanced_NS_in_stripe_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_advanced_NS_logged()
        price_advanced = pricing_page.get_price_advanced_annual_NS_in_stripe()
        assert price_advanced == pricing_env.PRICING_ADVANCED_NS_IN_STRIPE, 'Price Advanced not right'

    @pytest.mark.mac
    def test_correct_price_annual_proboundle_NS_in_stripe_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_proboundle_NS_logged()
        price_starter = pricing_page.get_price_pro_boundle_annual_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_PRO_BOUNDLE_NS_IN_STRIPE, 'Price Proboundle not right'

    @pytest.mark.mac
    def test_correct_price_starter_lifetime_NS_in_stripe_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_radiobutton_lifetime().click_button_buy_now_lifetime_starter_NS_logged()
        price_starter = pricing_page.get_price_starter_lifetime_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_STARTER_LIFETIME_NS_IN_STRIPE, 'Price Starter not right'

    @pytest.mark.mac
    def test_correct_price_lifetime_advanced_NS_in_stripe_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_radiobutton_lifetime().click_button_buy_now_lifetime_advanced_NS_logged()
        price_advanced = pricing_page.get_price_advanced_lifetime_NS_in_stripe()
        assert price_advanced == pricing_env.PRICING_ADVANCED_LIFETIME_NS_IN_STRIPE, 'Price Advanced not right'

    @pytest.mark.mac
    def test_correct_price_lifetime_proboundle_NS_in_stripe_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_radiobutton_lifetime().click_button_buy_now_lifetime_proboundle_NS_logged()
        price_starter = pricing_page.get_price_pro_boundle_lifetime_NS_in_stripe()
        assert price_starter == pricing_env.PRICING_PRO_BOUNDLE_LIFETIME_NS_IN_STRIPE, 'Price Proboundle not right'

    @pytest.mark.mac
    def test_access_license_annual_starter_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_starter_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_starter_license_displayed(), 'Starter license not displayed'

    @pytest.mark.mac
    def test_access_license_annual_advanced_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_advanced_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_advanced_license_displayed(), 'Advanced license not displayed'

    @pytest.mark.mac
    def test_access_license_annual_proboundle_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_proboundle_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_pro_NS_license_displayed(), 'Pro license not displayed'
        assert ucp_licences.is_basic_NC_license_displayed(), 'Basic license not displayed'

    @pytest.mark.mac
    def test_subscription_die_annual_starter_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_starter_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_starter_plan_subscription_displayed(), 'Starter plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    @pytest.mark.mac
    def test_subscription_die_annual_advanced_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_advanced_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_advanced_plan_subscription_displayed(), 'Advanced plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    @pytest.mark.mac
    def test_subscription_die_annual_proboundle_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_button_buy_now_proboundle_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_subscription = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_subscriptions_billing()
        assert ucp_subscription.is_proboundle_NS_plan_subscription_displayed(), 'Proboundle plan not displayed'
        assert ucp_subscription.is_term_1year_subscription_displayed(), 'Term not displayed'
        assert ucp_subscription.is_user_1user_subscription_displayed(), 'User not displayed'

    @pytest.mark.mac
    def test_access_license_lifetime_starter_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_radiobutton_lifetime().click_button_buy_now_lifetime_starter_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_starter_license_displayed(), 'Starter license not displayed'
        assert ucp_licences.is_license_lifetime_year100_displayed(), '100 Years license not displayed'

    @pytest.mark.mac
    def test_access_license_lifetime_advanced_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_radiobutton_lifetime().click_button_buy_now_lifetime_advanced_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_advanced_license_displayed(), 'Advanced license not displayed'
        assert ucp_licences.is_license_lifetime_year100_displayed(), '100 Years license not displayed'


    @pytest.mark.mac
    def test_access_license_lifetime_proboundle_NS_after_buy_in_mac(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_button_mac().click_radiobutton_lifetime().click_button_buy_now_lifetime_proboundle_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_pro_NS_license_displayed(), 'Pro license not displayed'
        assert ucp_licences.is_basic_NC_license_displayed(), 'Basic license not displayed'
        assert ucp_licences.is_license_lifetime_year100_displayed(), '100 Years license not displayed'

    def test_access_license_lifetime_starter_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_button_buy_now_lifetime_starter_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_starter_license_displayed(), 'Starter license not displayed'
        assert ucp_licences.is_license_lifetime_year100_displayed(), '100 Years license not displayed'

    def test_access_license_lifetime_advanced_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_button_buy_now_lifetime_advanced_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_advanced_license_displayed(), 'Advanced license not displayed'
        assert ucp_licences.is_license_lifetime_year100_displayed(), '100 Years license not displayed'

    def test_access_license_lifetime_proboundle_NS_after_buy(self, log_in, open_pricing_page, env):
        pricing_page = open_pricing_page.click_radiobutton_lifetime().click_button_buy_now_lifetime_proboundle_NS_logged()
        if not pricing_page.is_card_in_stripe_displayed():
            pricing_page.click_button_subscribe()
        else:
            pricing_page.set_card_number(env.numb_card).set_card_expiry(env.expiry_card). \
                set_card_cvc(env.cvc_card).set_card_name(env.card_name).click_button_subscribe()
        time.sleep(5)
        ucp_licences = pricing_page.click_button_menu_dropdown().\
            click_button_menu_dropdown_access_product()
        assert ucp_licences.is_pro_NS_license_displayed(), 'Pro license not displayed'
        assert ucp_licences.is_basic_NC_license_displayed(), 'Basic license not displayed'
        assert ucp_licences.is_license_lifetime_year100_displayed(), '100 Years license not displayed'

