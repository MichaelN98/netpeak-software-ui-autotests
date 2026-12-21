import time

import pytest
import NSW.environments.URLs as URLs
import NSW.environments.signup_env as signup_env


@pytest.mark.signup
@pytest.mark.regression
class TestSignupSecondPage:
    def test_url(self, open_signup_second_page):
        """"TC-12140"""
        signup_page = open_signup_second_page
        assert signup_page._get_current_url() == URLs.SIGNUP_SECOND_PAGE_URL, 'url is incorrect'

    def test_title_and_description(self, open_signup_second_page):
        """TC-20"""
        signup_second_page = open_signup_second_page
        title = signup_second_page._get_title()
        description = signup_second_page._get_description()
        assert all([title == signup_env.SIGNUP_TITLE, description == signup_env.SIGNUP_DESCRIPTION]), \
            'wrong title or description'

    def test_text_correctness(self, open_signup_second_page):
        """TC-24"""
        signup_second_page = open_signup_second_page
        login_button_name = signup_second_page.get_login_button_name()
        nav_bar_brand_desc_text = signup_second_page.get_nav_bar_brand_desc_text()
        nav_bar_login_desc_text = signup_second_page.get_nav_bar_login_desc_text()
        reg_title_text = signup_second_page.get_reg_title_text()
        reg_description_text = signup_second_page.get_reg_description_text()
        email_field_name = signup_second_page.get_email_field_name()
        continue_button_name = signup_second_page.get_continue_button_name()
        assert all([login_button_name == signup_env.SIGNUP_LOGIN_BUTTON_NAME,
                    nav_bar_brand_desc_text == signup_env.SIGNUP_NAV_BAR_BRAND_DESCRIPTION,
                    nav_bar_login_desc_text == signup_env.SIGNUP_NAV_BAR_LOGIN_DESCRIPTION,
                    reg_title_text == signup_env.SIGNUP_REG_TITLE,
                    reg_description_text == signup_env.SIGNUP_REG_DESCRIPTION,
                    email_field_name == signup_env.SIGNUP_EMAIL_FIELD_NAME,
                    continue_button_name == signup_env.SIGNUP_CONTINUE_BUTTON_NAME]), 'some text is invalid'

    def test_text_correctness_in_email_confirmation_form(self, open_signup_second_page, env):
        """TC-24"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.unregistered_valid_email).press_continue_button()
        email_confirmation_form_name = open_signup_second_page.get_email_confirmation_form_name()
        create_new_account_button_name = open_signup_second_page.get_continue_button_name()
        assert all([email_confirmation_form_name == signup_env.SIGNUP_EMAIL_CONFIRMATION_FORM_NAME,
                    create_new_account_button_name == signup_env.SIGNUP_CREATE_NEW_ACCOUNT_BUTTON_NAME]), \
            'some text is invalid'

    def test_email_field_placeholder(self, open_signup_second_page):
        """TC-26"""
        signup_second_page = open_signup_second_page
        email_placeholder = signup_second_page.get_email_field_placeholder()
        assert email_placeholder == signup_env.SIGNUP_EMAIL_FIELD_PLACEHOLDER, 'wrong placeholder'

    def test_blank_email_input(self, open_signup_second_page, env):
        """TC-25"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.blank_input)
        assert not signup_second_page.is_continue_button_enabled(), 'continue button is enabled'

    def test_valid_email_input(self, open_signup_second_page, env):
        """TC-27"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.unregistered_valid_email).press_continue_button()
        assert signup_second_page.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_invalid_email_input(self, open_signup_second_page, env):
        """TC-28"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email_without_dog).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong error message or warning'

    def test_existing_email_input(self, open_signup_second_page, env):
        """TC-30"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_EXISTING_EMAIL_MESSAGE]), \
            'wrong error message or warning'

    def test_long_valid_email_input(self, open_signup_second_page, env):
        """TC-31"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.long_valid_unregistered_email).submit_email_input()
        assert signup_second_page.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_short_valid_email_input(self, open_signup_second_page, env):
        """TC-32"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.short_valid_unregistered_email).submit_email_input()
        assert signup_second_page.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_max_email_field_length(self, open_signup_second_page, env):
        """TC-33. Only negative test of max field length. Max valid length was tested in TC-31"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.too_long_email).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field max border'

    def test_min_email_field_length(self, open_signup_second_page, env):
        """TC-33. Only negative test of min field length. Min valid length was tested in TC-32"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.too_short_email).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_with_digits_input(self, open_signup_second_page, env):
        """TC-34"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.valid_unregistered_email_with_digits).press_continue_button()
        assert signup_second_page.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_uppercase_email_input(self, open_signup_second_page, env):
        """TC-35"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.valid_unregistered_uppercase_email).press_continue_button()
        assert signup_second_page.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_lowercase_email_input(self, open_signup_second_page, env):
        """TC-36"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.valid_unregistered_lowercase_email).press_continue_button()
        assert signup_second_page.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_non_ascii_email_input(self, open_signup_second_page, env):
        """TC-11665"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.non_ascii_email).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_sql_injection_email_input(self, open_signup_second_page, env):
        """TC-11666"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.sql_injection_email).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_with_space_input(self, open_signup_second_page, env):
        """TC-11667"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email_with_space).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_without_local_part_input(self, open_signup_second_page, env):
        """TC-11670"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email_without_local_part).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_without_domain_part_input(self, open_signup_second_page, env):
        """TC-11670"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email_without_domain_part).submit_email_input()
        email_warning_tip = signup_second_page.get_email_warning_tip()
        invalid_email_message = signup_second_page.get_invalid_email_message()
        assert all([open_signup_second_page.is_email_field_warning_present(),
                    open_signup_second_page.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_input_email_and_then_clear(self, open_signup_second_page, env):
        """TC-37"""
        signup_second_page = open_signup_second_page
        open_signup_second_page.input_email(env.unregistered_valid_email).submit_email_input()
        if open_signup_second_page.is_email_confirmation_form_present():
            open_signup_second_page.clear_email_field()
        assert not signup_second_page.is_email_confirmation_form_present(), 'email confirmation form is still present'

    def test_valid_email_code_input(self, open_signup_third_page):
        """TC-38, TC-12220"""
        signup_third_page = open_signup_third_page
        assert signup_third_page._get_current_url() == URLs.SIGNUP_THIRD_PAGE_URL, 'signup password page is not opened'

    def test_invalid_email_code_input(self, open_signup_second_page, env):
        """TC-39"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.unregistered_valid_email).press_continue_button()\
            .input_email_verification_code(env.invalid_email_verification_code)
        invalid_message = signup_second_page.get_invalid_email_verification_code_message()
        assert invalid_message == signup_env.SIGNUP_INVALID_EMAIL_VERIFICATION_CODE_MESSAGE, \
            'wrong or absent invalid email verification code message'

    def test_email_code_input_with_restricted_chars(self, open_signup_second_page, env):
        """TC-40"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.unregistered_valid_email).press_continue_button()\
            .input_email_verification_code(env.email_verification_code_with_restricted_chars)
        invalid_message = signup_second_page.get_invalid_email_verification_code_message()
        assert invalid_message == signup_env.SIGNUP_INVALID_EMAIL_VERIFICATION_CODE_MESSAGE, \
            'wrong or absent invalid email verification code message'

    def test_email_code_input_from_second_cell(self, open_signup_second_page, env):
        """TC-41"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.unregistered_valid_email).press_continue_button()
        assert not signup_second_page.is_email_code_input_into_second_cell_available(
            signup_second_page.get_email_verification_code(env.unregistered_valid_email)), \
            'email verification code input into second cell is available'

    def test_email_code_loader_text(self, open_signup_second_page, env):
        """TC-42"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.unregistered_valid_email).press_continue_button()
        loader_text = signup_second_page.get_email_verification_code_loader_text()
        assert loader_text == signup_env.SIGNUP_EMAIL_CODE_LOADER_TEXT, 'loader text is absent or incorrect'

    def test_email_code_loader_time(self, open_signup_second_page, env):
        """TC-43"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email_for_signup_email_code_loader).press_continue_button()
        loader_time = signup_second_page.get_email_verification_code_loader_time()
        assert env.email_verification_code_loader_time_lower_limit <= loader_time <= \
               env.email_verification_code_loader_time_upper_limit, 'loader time is absent or incorrect'

    def test_resend_email_code_button_name(self, open_signup_second_page, env):
        """TC-44"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email_for_email_code_resending).press_continue_button()
        time.sleep(120)
        resend_code_button_name = signup_second_page.get_resend_code_button_name()
        assert resend_code_button_name == signup_env.SIGNUP_RESEND_CODE_BUTTON_NAME, \
            'resend code button is absent or name is invalid'

    def test_resend_email_code(self, open_signup_second_page, env):
        """TC-44"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.email_for_email_code_resending).press_continue_button()
        time.sleep(120)
        signup_second_page.press_resend_code_button()
        loader_time = signup_second_page.get_email_verification_code_loader_time()
        assert env.email_verification_code_loader_time_lower_limit <= loader_time <= \
               env.email_verification_code_loader_time_upper_limit, 'loader time is absent or incorrect'

    def test_email_code_tips(self, open_signup_second_page, env):
        """TC-45"""
        signup_second_page = open_signup_second_page
        signup_second_page.input_email(env.unregistered_valid_email).press_continue_button()
        email_code_tip = signup_second_page.get_email_code_tip()
        email_code_tooltip = signup_second_page.get_email_code_tooltip()
        assert all([email_code_tip == signup_env.SIGNUP_EMAIL_CODE_TIP,
                    email_code_tooltip == signup_env.SIGNUP_EMAIL_CODE_TOOLTIP]), 'missing or invalid tip ' \
                                                                                  'or/and tooltip'
