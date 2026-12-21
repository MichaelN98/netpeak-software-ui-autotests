import pytest
import NSW.environments.URLs as URLs
import NSW.environments.signup_env as signup_env


@pytest.mark.signup_popup
@pytest.mark.regression
class TestSignupFirstPagePopUp:
    def test_signup_url(self, open_signup_first_page_popup):
        """"TC-11621"""
        signup_first_page_popup = open_signup_first_page_popup
        assert signup_first_page_popup._get_current_url() == URLs.SIGNUP_FIRST_PAGE_POPUP_URL, 'url is incorrect'

    def test_text_correctness(self, open_signup_first_page_popup):
        """TC-11622, TC-11623, TC-11624"""
        signup_first_page_popup = open_signup_first_page_popup
        reg_title_text = signup_first_page_popup.get_reg_title_text()
        reg_description_text = signup_first_page_popup.get_reg_description_text()
        google_button_text = signup_first_page_popup.get_google_button_name()
        facebook_button_text = signup_first_page_popup.get_facebook_button_name()
        separator_text = signup_first_page_popup.get_separator_text()
        email_button_text = signup_first_page_popup.get_email_button_name()
        login_block_text = signup_first_page_popup.get_login_block_text()
        login_button_name = signup_first_page_popup.get_login_button_name()
        assert all([reg_title_text == signup_env.SIGNUP_REG_TITLE,
                    reg_description_text == signup_env.SIGNUP_REG_DESCRIPTION,
                    google_button_text == signup_env.SIGNUP_GOOGLE_BUTTON_NAME,
                    facebook_button_text == signup_env.SIGNUP_FACEBOOK_BUTTON_NAME,
                    separator_text == signup_env.SIGNUP_SEPARATOR,
                    email_button_text == signup_env.SIGNUP_EMAIL_BUTTON_NAME,
                    login_block_text == signup_env.SIGNUP_LOGIN_BLOCK_TEXT,
                    login_button_name == signup_env.SIGNUP_LOGIN_BUTTON_NAME]), 'some text is invalid'

    def test_google_signup_button(self, open_signup_first_page_popup):
        """TC-11627"""
        signup_first_page_popup = open_signup_first_page_popup
        google_login_url = signup_first_page_popup.mark_terms_checkbox().mark_policy_checkbox().\
            press_google_signup_button()._get_current_url()
        assert URLs.GOOGLE_LOGIN_URL in google_login_url, 'signup google button is invalid'

    def test_facebook_signup_button(self, open_signup_first_page_popup):
        """TC-11627"""
        signup_first_page_popup = open_signup_first_page_popup
        facebook_login_url = signup_first_page_popup.mark_terms_checkbox().mark_policy_checkbox().\
            press_facebook_signup_button()._get_current_url()
        assert URLs.FACEBOOK_LOGIN_URL in facebook_login_url, 'signup facebook button is invalid'

    def test_login_button(self, open_signup_first_page_popup):
        """TC-11644"""
        signup_first_page_popup = open_signup_first_page_popup
        login_page_url = signup_first_page_popup.click_login_button_in_signup_popup()._get_current_url()
        assert login_page_url == URLs.LOGIN_POPUP_URL, 'login button is invalid'

    def test_email_signup_button(self, open_signup_first_page_popup):
        """TC-11645"""
        signup_first_page_popup = open_signup_first_page_popup
        signup_second_page_url = signup_first_page_popup.mark_terms_checkbox().mark_policy_checkbox().\
            press_email_signup_button()._get_current_url()
        assert signup_second_page_url == URLs.SIGNUP_SECOND_PAGE_POPUP_URL, 'signup with email button is invalid'

    def test_cross_clicking(self, open_signup_first_page_popup):
        """TC-11646"""
        signup_first_page_popup = open_signup_first_page_popup
        url = signup_first_page_popup.press_on_the_cross()._get_current_url()
        assert url == URLs.PRICING_URL, 'cross button doesn`t work correctly'

    def test_escape_clicking(self, open_signup_first_page_popup):
        """TC-11647"""
        signup_first_page_popup = open_signup_first_page_popup
        url = signup_first_page_popup.press_escape_button()._get_current_url()
        assert url == URLs.PRICING_URL, 'escape button doesn`t work correctly'

    def test_checkboxes_for_en_ip_users(self, open_signup_first_page_popup):
        """TC-11636"""
        signup_first_page_popup = open_signup_first_page_popup
        terms_label_text = signup_first_page_popup.get_terms_label_text()
        policy_label_text = signup_first_page_popup.get_policy_label_text()
        news_label_text = signup_first_page_popup.get_news_label_text()
        assert all([terms_label_text == signup_env.SIGNUP_TERMS_LABEL_TEXT,
                    policy_label_text == signup_env.SIGNUP_POLICY_LABEL_TEXT,
                    news_label_text == signup_env.SIGNUP_NEWS_LABEL_TEXT]), 'some checkbox is invalid'

    @pytest.mark.for_not_en_ip_user
    def test_checkboxes_for_not_en_ip_users(self, open_signup_first_page_popup):
        """TC-11637"""
        signup_first_page_popup = open_signup_first_page_popup
        if not signup_first_page_popup.is_en_user():
            policy_and_terms_text = signup_first_page_popup.get_policy_and_terms_text()
            assert policy_and_terms_text == signup_env.SIGNUP_POLICY_AND_TERMS_TEXT, 'some checkbox is invalid'
        else:
            assert True

    def test_mark_all_checkboxes(self, open_signup_first_page_popup):
        """TC-11638"""
        signup_first_page_popup = open_signup_first_page_popup
        signup_second_page_url = signup_first_page_popup.mark_terms_checkbox().mark_policy_checkbox().\
            mark_news_checkbox().press_email_signup_button()._get_current_url()
        assert signup_second_page_url == URLs.SIGNUP_SECOND_PAGE_POPUP_URL, 'signup with email button is invalid'

    def test_dont_mark_checkboxes(self, open_signup_first_page_popup):
        """TC-11639"""
        signup_first_page_popup = open_signup_first_page_popup
        signup_first_page_popup.press_email_signup_button()
        policy_error_text = signup_first_page_popup.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    signup_first_page_popup.is_terms_checkbox_red(),
                    signup_first_page_popup.is_policy_checkbox_red(),
                    signup_first_page_popup.is_news_checkbox_not_red()]),\
            'error message is absent or some checkbox has wrong color'

    def test_mark_only_terms_checkbox(self, open_signup_first_page_popup):
        """TC-11640"""
        signup_first_page_popup = open_signup_first_page_popup
        signup_first_page_popup.mark_terms_checkbox().press_google_signup_button()
        policy_error_text = signup_first_page_popup.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    not signup_first_page_popup.is_terms_checkbox_red(),
                    signup_first_page_popup.is_policy_checkbox_red(),
                    signup_first_page_popup.is_news_checkbox_not_red()]),\
            'error message is absent or some checkbox has wrong color'

    def test_mark_only_policy_checkbox(self, open_signup_first_page_popup):
        """TC-11640"""
        signup_first_page_popup = open_signup_first_page_popup
        signup_first_page_popup.mark_policy_checkbox().press_facebook_signup_button()
        policy_error_text = signup_first_page_popup.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    signup_first_page_popup.is_terms_checkbox_red(),
                    not signup_first_page_popup.is_policy_checkbox_red(),
                    signup_first_page_popup.is_news_checkbox_not_red()]),\
            'error message is absent or some checkbox has wrong color'

    def test_mark_only_news_checkbox(self, open_signup_first_page_popup):
        """TC-11640"""
        signup_first_page_popup = open_signup_first_page_popup
        signup_first_page_popup.mark_news_checkbox().press_email_signup_button()
        policy_error_text = signup_first_page_popup.get_policy_error_text()
        assert all([policy_error_text == signup_env.SIGNUP_POLICY_ERROR_TEXT,
                    signup_first_page_popup.is_terms_checkbox_red(),
                    signup_first_page_popup.is_policy_checkbox_red(),
                    signup_first_page_popup.is_news_checkbox_not_red()]),\
            'error message is absent or some checkbox has wrong color'

    @pytest.mark.for_not_en_ip_user
    def test_terms_and_policy_links_correctness(self, open_signup_first_page_popup):
        """TC-11641"""
        signup_first_page_popup = open_signup_first_page_popup
        if signup_first_page_popup.is_en_user():
            terms_url = signup_first_page_popup.press_terms_link_for_en_ip_user()._switch_to_tab(1)._get_current_url()
            signup_first_page_popup._close_current_tab()._switch_to_tab(0)
            policy_url = signup_first_page_popup.press_policy_link_for_en_ip_user()._switch_to_tab(1)._get_current_url()
        else:
            terms_url = signup_first_page_popup.press_terms_link_for_not_en_ip_user()._switch_to_tab(1).\
                _get_current_url()
            signup_first_page_popup._close_current_tab()._switch_to_tab(0)
            policy_url = signup_first_page_popup.press_policy_link_for_not_en_ip_user()._switch_to_tab(1).\
                _get_current_url()
        assert all([terms_url == URLs.TERMS_OF_USE_PAGE_URL,
                    policy_url == URLs.PRIVACY_POLICY_PAGE_URL]), 'some link is incorrect'
