import time

import pytest
import NSW.environments.URLs as URLs
import NSW.environments.signup_env as signup_env


@pytest.mark.signup_popup
@pytest.mark.regression
class TestSignupSecondPagePopUp:
    def test_url(self, open_signup_second_page_popup):
        """"TC-12140"""
        signup_second_page_popup = open_signup_second_page_popup
        assert signup_second_page_popup._get_current_url() == URLs.SIGNUP_SECOND_PAGE_POPUP_URL, 'url is incorrect'

    def test_text_correctness(self, open_signup_second_page_popup):
        """TC-11651"""
        signup_second_page_popup = open_signup_second_page_popup
        reg_title_text = signup_second_page_popup.get_reg_title_text()
        reg_description_text = signup_second_page_popup.get_reg_description_text()
        email_field_name = signup_second_page_popup.get_email_field_name()
        continue_button_name = signup_second_page_popup.get_continue_button_name()
        login_block_text = signup_second_page_popup.get_login_block_text()
        login_button_name = signup_second_page_popup.get_login_button_name()
        backlink_to_first_page_text = signup_second_page_popup.get_backlink_to_first_page_text()
        assert all([reg_title_text == signup_env.SIGNUP_REG_TITLE,
                    reg_description_text == signup_env.SIGNUP_REG_DESCRIPTION,
                    email_field_name == signup_env.SIGNUP_EMAIL_FIELD_NAME,
                    continue_button_name == signup_env.SIGNUP_CONTINUE_BUTTON_NAME,
                    login_button_name == signup_env.SIGNUP_LOGIN_BUTTON_NAME,
                    login_block_text == signup_env.SIGNUP_LOGIN_BLOCK_TEXT,
                    backlink_to_first_page_text == signup_env.SIGNUP_BACKLINK_TO_FIRST_PAGE_TEXT]),\
            'some text is invalid'

    def test_text_correctness_in_email_confirmation_form(self, open_signup_second_page_popup, env):
        """TC-11651"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).press_continue_button()
        email_confirmation_form_name = signup_second_page_popup.get_email_confirmation_form_name()
        create_new_account_button_name = signup_second_page_popup.get_continue_button_name()
        assert all([email_confirmation_form_name == signup_env.SIGNUP_EMAIL_CONFIRMATION_FORM_NAME,
                    create_new_account_button_name == signup_env.SIGNUP_CREATE_NEW_ACCOUNT_BUTTON_NAME]), \
            'some text is invalid'

    def test_email_field_placeholder(self, open_signup_second_page_popup):
        """TC-11653"""
        signup_second_page_popup = open_signup_second_page_popup
        email_placeholder = signup_second_page_popup.get_email_field_placeholder()
        assert email_placeholder == signup_env.SIGNUP_EMAIL_FIELD_PLACEHOLDER, 'wrong placeholder'

    def test_blank_email_input(self, open_signup_second_page_popup, env):
        """TC-11652"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.blank_input)
        assert not signup_second_page_popup.is_continue_button_enabled(), 'continue button is enabled'

    def test_valid_email_input(self, open_signup_second_page_popup, env):
        """TC-11654"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).press_continue_button()
        assert signup_second_page_popup.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_invalid_email_input(self, open_signup_second_page_popup, env):
        """TC-11655"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email_without_dog).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong error message or warning'

    def test_existing_email_input(self, open_signup_second_page_popup, env):
        """TC-11657"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_EXISTING_EMAIL_MESSAGE]), \
            'wrong error message or warning'

    def test_long_valid_email_input(self, open_signup_second_page_popup, env):
        """TC-11658"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.long_valid_unregistered_email).submit_email_input()
        assert signup_second_page_popup.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_short_valid_email_input(self, open_signup_second_page_popup, env):
        """TC-11659"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.short_valid_unregistered_email).submit_email_input()
        assert signup_second_page_popup.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_max_email_field_length(self, open_signup_second_page_popup, env):
        """TC-11660. Only negative test of max field length. Max valid length was tested in TC-11658"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.too_long_email).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field max border'

    def test_min_email_field_length(self, open_signup_second_page_popup, env):
        """TC-11660. Only negative test of min field length. Min valid length was tested in TC-11659"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.too_short_email).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_with_digits_input(self, open_signup_second_page_popup, env):
        """TC-11661"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.valid_unregistered_email_with_digits).press_continue_button()
        assert signup_second_page_popup.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_uppercase_email_input(self, open_signup_second_page_popup, env):
        """TC-11662"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.valid_unregistered_uppercase_email).press_continue_button()
        assert signup_second_page_popup.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_lowercase_email_input(self, open_signup_second_page_popup, env):
        """TC-11663"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.valid_unregistered_lowercase_email).press_continue_button()
        assert signup_second_page_popup.is_email_confirmation_form_present(), 'no email confirmation form appeared'

    def test_non_ascii_email_input(self, open_signup_second_page_popup, env):
        """TC-11671"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.non_ascii_email).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_sql_injection_email_input(self, open_signup_second_page_popup, env):
        """TC-11672"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.sql_injection_email).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_with_space_input(self, open_signup_second_page_popup, env):
        """TC-11673"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email_with_space).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_without_local_part_input(self, open_signup_second_page_popup, env):
        """TC-11676"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email_without_local_part).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_email_without_domain_part_input(self, open_signup_second_page_popup, env):
        """TC-11676"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email_without_domain_part).submit_email_input()
        email_warning_tip = signup_second_page_popup.get_email_warning_tip()
        invalid_email_message = signup_second_page_popup.get_invalid_email_message()
        assert all([signup_second_page_popup.is_email_field_warning_present(),
                    signup_second_page_popup.is_continue_button_enabled() is False,
                    email_warning_tip == signup_env.SIGNUP_EMAIL_WARNING_TIP,
                    invalid_email_message == signup_env.SIGNUP_INVALID_EMAIL_MESSAGE]), 'wrong email field min border'

    def test_input_email_and_then_clear(self, open_signup_second_page_popup, env):
        """TC-11664"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).submit_email_input()
        if signup_second_page_popup.is_email_confirmation_form_present():
            signup_second_page_popup.clear_email_field()
        assert not signup_second_page_popup.is_email_confirmation_form_present(),\
            'email confirmation form is still present'

    def test_cross_clicking(self, open_signup_second_page_popup):
        """TC-11678"""
        signup_second_page_popup = open_signup_second_page_popup
        url = signup_second_page_popup.press_on_the_cross()._get_current_url()
        assert url in URLs.PRICING_URL, 'cross button doesn`t work correctly'

    def test_escape_clicking(self, open_signup_second_page_popup, env):
        """TC-11679"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email)
        url = signup_second_page_popup.press_escape_button()._get_current_url()
        assert url in URLs.PRICING_URL, 'escape button doesn`t work correctly'

    def test_valid_email_code_input(self, open_signup_third_page_popup):
        """TC-11682, TC-12361"""
        signup_third_page_popup = open_signup_third_page_popup
        assert signup_third_page_popup._get_current_url() == URLs.SIGNUP_THIRD_PAGE_POPUP_URL,\
            'signup password popup is not opened'

    def test_invalid_email_code_input(self, open_signup_second_page_popup, env):
        """TC-11683"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).press_continue_button()\
            .input_email_verification_code(env.invalid_email_verification_code)
        invalid_message = signup_second_page_popup.get_invalid_email_verification_code_message()
        assert invalid_message == signup_env.SIGNUP_INVALID_EMAIL_VERIFICATION_CODE_MESSAGE, \
            'wrong or absent invalid email verification code message'

    def test_email_code_input_with_restricted_chars(self, open_signup_second_page_popup, env):
        """TC-11684"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).press_continue_button()\
            .input_email_verification_code(env.email_verification_code_with_restricted_chars)
        invalid_message = signup_second_page_popup.get_invalid_email_verification_code_message()
        assert invalid_message == signup_env.SIGNUP_INVALID_EMAIL_VERIFICATION_CODE_MESSAGE, \
            'wrong or absent invalid email verification code message'

    def test_email_code_input_from_second_cell(self, open_signup_second_page_popup, env):
        """TC-11685"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).press_continue_button()
        assert not signup_second_page_popup.is_email_code_input_into_second_cell_available(
            signup_second_page_popup.get_email_verification_code(env.unregistered_valid_email)), \
            'email verification code input into second cell is available'

    def test_email_code_loader_text(self, open_signup_second_page_popup, env):
        """TC-11686"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).press_continue_button()
        loader_text = signup_second_page_popup.get_email_verification_code_loader_text()
        assert loader_text == signup_env.SIGNUP_EMAIL_CODE_LOADER_TEXT, 'loader text is absent or incorrect'

    def test_email_code_loader_time(self, open_signup_second_page_popup, env):
        """TC-11687"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email_for_signup_email_code_loader).press_continue_button()
        loader_time = signup_second_page_popup.get_email_verification_code_loader_time()
        assert env.email_verification_code_loader_time_lower_limit <= loader_time <= \
               env.email_verification_code_loader_time_upper_limit, 'loader time is absent or incorrect'

    def test_resend_email_code_button_name(self, open_signup_second_page_popup, env):
        """TC-11688"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email_for_email_code_resending).press_continue_button()
        time.sleep(120)
        resend_code_button_name = signup_second_page_popup.get_resend_code_button_name()
        assert resend_code_button_name == signup_env.SIGNUP_RESEND_CODE_BUTTON_NAME, \
            'resend code button is absent or name is invalid'

    def test_resend_email_code(self, open_signup_second_page_popup, env):
        """TC-11688"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.email_for_email_code_resending).press_continue_button()
        time.sleep(120)
        signup_second_page_popup.press_resend_code_button()
        loader_time = signup_second_page_popup.get_email_verification_code_loader_time()
        assert env.email_verification_code_loader_time_lower_limit <= loader_time <= \
               env.email_verification_code_loader_time_upper_limit, 'loader time is absent or incorrect'

    def test_email_code_tips(self, open_signup_second_page_popup, env):
        """TC-11689"""
        signup_second_page_popup = open_signup_second_page_popup
        signup_second_page_popup.input_email(env.unregistered_valid_email).press_continue_button()
        email_code_tip = signup_second_page_popup.get_email_code_tip()
        email_code_tooltip = signup_second_page_popup.get_email_code_tooltip()
        assert all([email_code_tip == signup_env.SIGNUP_EMAIL_CODE_TIP,
                    email_code_tooltip == signup_env.SIGNUP_EMAIL_CODE_TOOLTIP]),\
            'missing or invalid tip or/and tooltip'
