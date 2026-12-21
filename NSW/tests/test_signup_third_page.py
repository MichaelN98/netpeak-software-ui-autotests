import time

import pytest
import NSW.environments.URLs as URLs
import NSW.environments.signup_env as signup_env


@pytest.mark.signup
@pytest.mark.regression
class TestSignupThirdPage:
    def test_text_correctness(self, open_signup_third_page):
        """"TC-12221"""
        signup_third_page = open_signup_third_page
        login_button_name = signup_third_page.get_login_button_name()
        nav_bar_brand_desc_text = signup_third_page.get_nav_bar_brand_desc_text()
        nav_bar_login_desc_text = signup_third_page.get_nav_bar_login_desc_text()
        reg_title_text = signup_third_page.get_reg_title_text()
        reg_description_text = signup_third_page.get_reg_description_text()
        back_button_name = signup_third_page.get_back_button_name()
        password_field_name = signup_third_page.get_password_field_name()
        generate_password_button_name = signup_third_page.get_generate_password_button_name()
        password_field_placeholder = signup_third_page.get_password_field_placeholder()
        confirm_password_field_name = signup_third_page.get_confirm_password_field_name()
        confirm_password_field_placeholder = signup_third_page.get_confirm_password_field_placeholder()
        finish_button_name = signup_third_page.get_finish_button_name()
        download_description = signup_third_page.get_download_description()
        assert all([login_button_name == signup_env.SIGNUP_LOGIN_BUTTON_NAME,
                    nav_bar_brand_desc_text == signup_env.SIGNUP_NAV_BAR_BRAND_DESCRIPTION,
                    nav_bar_login_desc_text == signup_env.SIGNUP_NAV_BAR_LOGIN_DESCRIPTION,
                    reg_title_text == signup_env.SIGNUP_PASSWORD_REG_TITLE,
                    reg_description_text == signup_env.SIGNUP_PASSWORD_REG_DESCRIPTION,
                    back_button_name == signup_env.SIGNUP_BACK_BUTTON_NAME,
                    password_field_name == signup_env.SIGNUP_PASSWORD_FIELD_NAME,
                    generate_password_button_name == signup_env.SIGNUP_GENERATE_PASSWORD_BUTTON_NAME,
                    password_field_placeholder == signup_env.SIGNUP_PASSWORD_FIELD_PLACEHOLDER,
                    confirm_password_field_name == signup_env.SIGNUP_CONFIRM_PASSWORD_FIELD_NAME,
                    confirm_password_field_placeholder == signup_env.SIGNUP_CONFIRM_PASSWORD_FIELD_PLACEHOLDER,
                    finish_button_name == signup_env.SIGNUP_FINISH_BUTTON_NAME,
                    download_description == signup_env.SIGNUP_DOWNLOAD_DESCRIPTION,
                    signup_third_page.is_password_field_lock_present(),
                    signup_third_page.is_confirm_password_field_lock_present()]), \
            'some elements are absent or text is invalid'

    def test_generate_password_button_pressing(self, open_signup_third_page):
        """TC-46"""
        signup_third_page = open_signup_third_page
        signup_third_page.press_generate_password()
        generated_password = signup_third_page.get_password()
        generated_confirmed_password = signup_third_page.get_confirmed_password()
        assert all([len(generated_password) == len(generated_confirmed_password) == 10,
                    generated_password == generated_confirmed_password]), \
            'generate password button doesn`t work or passwords are not same'

    def test_generate_password_button_few_times_pressing(self, open_signup_third_page):
        """TC-47"""
        signup_third_page = open_signup_third_page
        signup_third_page.press_generate_password()
        generated_password_1 = signup_third_page.get_password()
        generated_confirmed_password_1 = signup_third_page.get_confirmed_password()
        signup_third_page.press_generate_password()
        generated_password_2 = signup_third_page.get_password()
        generated_confirmed_password_2 = signup_third_page.get_confirmed_password()
        signup_third_page.press_generate_password()
        generated_password_3 = signup_third_page.get_password()
        generated_confirmed_password_3 = signup_third_page.get_confirmed_password()
        assert all([len(generated_password_1) == len(generated_confirmed_password_1) == 10,
                    generated_password_1 == generated_confirmed_password_1,
                    len(generated_password_2) == len(generated_confirmed_password_2) == 10,
                    generated_password_2 == generated_confirmed_password_2,
                    len(generated_password_3) == len(generated_confirmed_password_3) == 10,
                    generated_password_3 == generated_confirmed_password_3]), \
            'generate password button doesn`t work or passwords are not same'

    def test_same_valid_passwords_input(self, open_signup_third_page, env):
        """TC-48"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.valid_password_for_signup)
        signup_third_page.input_confirmed_password(env.valid_password_for_signup)
        assert all([signup_third_page.is_password_field_successfully_filled(),
                    signup_third_page.is_confirm_password_field_successfully_filled(),
                    signup_third_page.is_finish_button_enabled()]), \
            'fields are not green or finish button is disabled'

    def test_different_passwords_input(self, open_signup_third_page, env):
        """TC-49"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.valid_password_for_signup)
        signup_third_page.input_confirmed_password(env.password)
        confirm_password_field_error = signup_third_page.get_confirm_password_field_error_message()
        assert all([signup_third_page.is_password_field_successfully_filled(),
                    signup_third_page.is_confirm_password_field_wrong_filled(),
                    not signup_third_page.is_finish_button_enabled(),
                    confirm_password_field_error == signup_env.SIGNUP_PASSWORD_FIELD_ERROR_MESSAGE]), \
            'fields colors are incorrect or error text is absent/wrong or finish button is enabled'

    def test_empty_password_input(self, open_signup_third_page, env):
        """TC-50"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.valid_password_for_signup).clear_password_field()
        signup_third_page.input_confirmed_password(env.valid_password_for_signup)
        password_field_error = signup_third_page.get_password_field_error_message()
        confirm_password_field_error = signup_third_page.get_confirm_password_field_error_message()
        assert all([signup_third_page.is_password_field_wrong_filled(),
                    signup_third_page.is_confirm_password_field_wrong_filled(),
                    not signup_third_page.is_finish_button_enabled(),
                    password_field_error == signup_env.SIGNUP_BLANK_PASSWORD_FIELD_ERROR_MESSAGE,
                    confirm_password_field_error == signup_env.SIGNUP_PASSWORD_FIELD_ERROR_MESSAGE]), \
            'fields colors are incorrect or errors text is absent/wrong or finish button is enabled'

    def test_empty_confirm_password_input(self, open_signup_third_page, env):
        """TC-50"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.valid_password_for_signup)
        signup_third_page.input_confirmed_password(env.valid_password_for_signup).clear_confirm_password_field()
        confirm_password_field_error = signup_third_page.get_confirm_password_field_error_message()
        assert all([signup_third_page.is_password_field_successfully_filled(),
                    signup_third_page.is_confirm_password_field_wrong_filled(),
                    not signup_third_page.is_finish_button_enabled(),
                    confirm_password_field_error == signup_env.SIGNUP_PASSWORD_FIELD_ERROR_MESSAGE]), \
            'fields colors are incorrect or errors text is absent/wrong or finish button is enabled'

    def test_short_valid_passwords_input(self, open_signup_third_page, env):
        """TC-51"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.valid_short_password)
        signup_third_page.input_confirmed_password(env.valid_short_password)
        assert all([signup_third_page.is_password_field_successfully_filled(),
                    signup_third_page.is_confirm_password_field_successfully_filled(),
                    signup_third_page.is_finish_button_enabled()]), \
            'fields are not green or finish button is disabled'

    def test_too_short_passwords_input(self, open_signup_third_page, env):
        """TC-51"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.short_invalid_password)
        signup_third_page.input_confirmed_password(env.short_invalid_password)
        password_field_error = signup_third_page.get_password_field_error_message()
        assert all([signup_third_page.is_password_field_wrong_filled(),
                    signup_third_page.is_confirm_password_field_successfully_filled(),
                    not signup_third_page.is_finish_button_enabled(),
                    password_field_error == signup_env.SIGNUP_PASSWORD_FIELD_ERROR_MESSAGE]), \
            'fields colors are incorrect or error text is absent/wrong or finish button is enabled'

    def test_long_valid_passwords_input(self, open_signup_third_page, env):
        """TC-52"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.long_valid_password)
        signup_third_page.input_confirmed_password(env.long_valid_password)
        assert all([signup_third_page.is_password_field_successfully_filled(),
                    signup_third_page.is_confirm_password_field_successfully_filled(),
                    signup_third_page.is_finish_button_enabled()]), \
            'fields are not green or finish button is disabled'

    def test_too_long_passwords_input(self, open_signup_third_page, env):
        """TC-52"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.long_invalid_password)
        signup_third_page.input_confirmed_password(env.long_invalid_password)
        password_field_error = signup_third_page.get_password_field_error_message()
        assert all([signup_third_page.is_password_field_wrong_filled(),
                    signup_third_page.is_confirm_password_field_successfully_filled(),
                    not signup_third_page.is_finish_button_enabled(),
                    password_field_error == signup_env.SIGNUP_TOO_LONG_PASSWORD_FIELD_ERROR_MESSAGE]), \
            'fields colors are incorrect or error text is absent/wrong or finish button is enabled'

    def test_back_button_pressing(self, open_signup_third_page):
        """TC-53"""
        signup_third_page = open_signup_third_page
        signup_third_page.press_back_button()
        assert signup_third_page._get_current_url() == URLs.SIGNUP_SECOND_PAGE_URL, \
            'signup second page is not opened'

    def test_show_password_buttons(self, open_signup_third_page, env):
        """TC-54"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.valid_password_for_signup)
        signup_third_page.input_confirmed_password(env.valid_password_for_signup)
        is_show_pass_eye_disabled_present = signup_third_page.is_show_pass_eye_disabled_present()
        is_show_confirmed_pass_eye_disabled_present = signup_third_page.is_show_confirmed_pass_eye_disabled_present()
        signup_third_page.press_show_password_btn().press_show_confirmed_password_btn()
        is_show_pass_eye_enabled_present = signup_third_page.is_show_pass_eye_enabled_present()
        is_show_confirmed_pass_eye_enabled_present = signup_third_page.is_show_confirmed_pass_eye_enabled_present()
        signup_third_page.press_show_password_btn().press_show_confirmed_password_btn()
        assert all([is_show_pass_eye_disabled_present,
                    is_show_confirmed_pass_eye_disabled_present,
                    is_show_pass_eye_enabled_present,
                    is_show_confirmed_pass_eye_enabled_present,
                    signup_third_page.is_show_pass_eye_disabled_present(),
                    signup_third_page.is_show_confirmed_pass_eye_disabled_present()]), \
            'show password eyes are absent or don`t work'

    def test_non_ascii_passwords_input(self, open_signup_third_page, env):
        """TC-55"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.non_ascii_password)
        signup_third_page.input_confirmed_password(env.non_ascii_password)
        assert all([signup_third_page.is_password_field_successfully_filled(),
                    signup_third_page.is_confirm_password_field_successfully_filled(),
                    signup_third_page.is_finish_button_enabled()]), \
            'fields are not green or finish button is disabled'

    def test_password_confirming_and_back(self, open_signup_third_page, env):
        """TC-57"""
        signup_third_page = open_signup_third_page
        signup_third_page.input_password(env.valid_password_for_signup).\
            input_confirmed_password(env.valid_password_for_signup).press_finish_button()
        time.sleep(5)
        download_page_url = signup_third_page._get_current_url()
        signup_third_page.press_back_browser_button(download_page_url)
        licenses_url = signup_third_page._get_current_url()
        assert all([URLs.THANK_YOU_DOWNLOAD_PAGE_URL in download_page_url,
                    licenses_url == URLs.LICENCES_PAGE_URL]), 'opened page url is not equal to licenses url'
