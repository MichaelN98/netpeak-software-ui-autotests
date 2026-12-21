import time

import pytest
import NSW.environments.URLs as URLs
import NSW.environments.signup_env as signup_env


@pytest.mark.signup
@pytest.mark.regression
class TestSignupFirstPage:
    def test_signup_url(self, open_signup_page):
        """"TC-2, TC-10"""
        signup_page = open_signup_page
        assert signup_page._get_current_url() == URLs.SIGNUP_URL, 'url is incorrect'

    def test_title_and_description(self, open_signup_page):
        """TC-3"""
        signup_page = open_signup_page
        title = signup_page._get_title()
        description = signup_page._get_description()
        assert all([title == signup_env.SIGNUP_TITLE, description == signup_env.SIGNUP_DESCRIPTION]), \
            'wrong title or description'

    def test_text_correctness(self, open_signup_page):
        """TC-7"""
        signup_page = open_signup_page
        login_button_name = signup_page.get_login_button_name()
        nav_bar_brand_desc_text = signup_page.get_nav_bar_brand_desc_text()
        nav_bar_login_desc_text = signup_page.get_nav_bar_login_desc_text()
        reg_title_text = signup_page.get_reg_title_text()
        reg_description_text = signup_page.get_reg_description_text()
        google_button_text = signup_page.get_google_button_name()
        facebook_button_text = signup_page.get_facebook_button_name()
        separator_text = signup_page.get_separator_text()
        email_button_text = signup_page.get_email_button_name()
        assert all([login_button_name == signup_env.SIGNUP_LOGIN_BUTTON_NAME,
                    nav_bar_brand_desc_text == signup_env.SIGNUP_NAV_BAR_BRAND_DESCRIPTION,
                    nav_bar_login_desc_text == signup_env.SIGNUP_NAV_BAR_LOGIN_DESCRIPTION,
                    reg_title_text == signup_env.SIGNUP_REG_TITLE,
                    reg_description_text == signup_env.SIGNUP_REG_DESCRIPTION,
                    google_button_text == signup_env.SIGNUP_GOOGLE_BUTTON_NAME,
                    facebook_button_text == signup_env.SIGNUP_FACEBOOK_BUTTON_NAME,
                    separator_text == signup_env.SIGNUP_SEPARATOR,
                    email_button_text == signup_env.SIGNUP_EMAIL_BUTTON_NAME]), 'some text is invalid'

    def test_google_signup_button(self, open_signup_page):
        """TC-8"""
        signup_page = open_signup_page
        google_login_url = signup_page.mark_terms_checkbox().mark_policy_checkbox().press_google_signup_button().\
            _get_current_url()
        assert URLs.GOOGLE_LOGIN_URL in google_login_url, 'signup google button is invalid'

    def test_facebook_signup_button(self, open_signup_page):
        """TC-8"""
        signup_page = open_signup_page
        facebook_login_url = signup_page.mark_terms_checkbox().mark_policy_checkbox().press_facebook_signup_button().\
            _get_current_url()
        assert URLs.FACEBOOK_LOGIN_URL in facebook_login_url, 'signup facebook button is invalid'

    def test_login_button(self, open_signup_page):
        """TC-11"""
        signup_page = open_signup_page
        login_page_url = signup_page.press_login_button()._get_current_url()
        assert login_page_url == URLs.LOGIN_URL, 'login button is invalid'

    def test_email_signup_button(self, open_signup_page):
        """TC-12"""
        signup_page = open_signup_page
        signup_second_page_url = signup_page.mark_terms_checkbox().mark_policy_checkbox().press_email_signup_button().\
            _get_current_url()
        assert signup_second_page_url == URLs.SIGNUP_SECOND_PAGE_URL, 'signup with email button is invalid'

    def test_checkboxes_for_en_ip_users(self, open_signup_page):
        """TC-13"""
        signup_page = open_signup_page
        terms_label_text = signup_page.get_terms_label_text()
        policy_label_text = signup_page.get_policy_label_text()
        news_label_text = signup_page.get_news_label_text()
        assert all([terms_label_text == signup_env.SIGNUP_TERMS_LABEL_TEXT,
                    policy_label_text == signup_env.SIGNUP_POLICY_LABEL_TEXT,
                    news_label_text == signup_env.SIGNUP_NEWS_LABEL_TEXT]), 'some checkbox is invalid'

    @pytest.mark.for_not_en_ip_user
    def test_checkboxes_for_not_en_ip_users(self, open_signup_page):
        """TC-14"""
        signup_page = open_signup_page
        if not signup_page.is_en_user():
            policy_and_terms_text = signup_page.get_policy_and_terms_text()
            assert policy_and_terms_text == signup_env.SIGNUP_POLICY_AND_TERMS_TEXT, 'some checkbox is invalid'
        else:
            assert True

    def test_mark_all_checkboxes(self, open_signup_page):
        """TC-15"""
        signup_page = open_signup_page
        signup_second_page_url = signup_page.mark_terms_checkbox().mark_policy_checkbox().mark_news_checkbox()\
            .press_email_signup_button()._get_current_url()
        assert signup_second_page_url == URLs.SIGNUP_SECOND_PAGE_URL, 'signup with email button is invalid'

    def test_dont_mark_checkboxes(self, open_signup_page):
        """TC-16"""
        signup_page = open_signup_page
        signup_page.press_email_signup_button()
        policy_error_text = signup_page.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    signup_page.is_terms_checkbox_red(),
                    signup_page.is_policy_checkbox_red(),
                    signup_page.is_news_checkbox_not_red()]), 'error message is absent or some checkbox has wrong color'

    def test_mark_only_terms_checkbox(self, open_signup_page):
        """TC-17"""
        signup_page = open_signup_page
        signup_page.mark_terms_checkbox().press_google_signup_button()
        policy_error_text = signup_page.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    not signup_page.is_terms_checkbox_red(),
                    signup_page.is_policy_checkbox_red(),
                    signup_page.is_news_checkbox_not_red()]), 'error message is absent or some checkbox has wrong color'

    def test_mark_only_policy_checkbox(self, open_signup_page):
        """TC-17"""
        signup_page = open_signup_page
        signup_page.mark_policy_checkbox().press_facebook_signup_button()
        policy_error_text = signup_page.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    signup_page.is_terms_checkbox_red(),
                    not signup_page.is_policy_checkbox_red(),
                    signup_page.is_news_checkbox_not_red()]), 'error message is absent or some checkbox has wrong color'

    def test_mark_only_news_checkbox(self, open_signup_page):
        """TC-17"""
        signup_page = open_signup_page
        signup_page.mark_news_checkbox().press_email_signup_button()
        policy_error_text = signup_page.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    signup_page.is_terms_checkbox_red(),
                    signup_page.is_policy_checkbox_red(),
                    signup_page.is_news_checkbox_not_red()]), 'error message is absent or some checkbox has wrong color'

    @pytest.mark.for_not_en_ip_user
    def test_terms_and_policy_links_correctness(self, open_signup_page):
        """TC-18"""
        signup_page = open_signup_page
        if signup_page.is_en_user():
            terms_url = signup_page.press_terms_link_for_en_ip_user()._switch_to_tab(1)._get_current_url()
            signup_page._close_current_tab()._switch_to_tab(0)
            policy_url = signup_page.press_policy_link_for_en_ip_user()._switch_to_tab(1)._get_current_url()
        else:
            terms_url = signup_page.press_terms_link_for_not_en_ip_user()._switch_to_tab(1)._get_current_url()
            signup_page._close_current_tab()._switch_to_tab(0)
            policy_url = signup_page.press_policy_link_for_not_en_ip_user()._switch_to_tab(1)._get_current_url()
        assert all([terms_url == URLs.TERMS_OF_USE_PAGE_URL,
                    policy_url == URLs.PRIVACY_POLICY_PAGE_URL]), 'some link is incorrect'
