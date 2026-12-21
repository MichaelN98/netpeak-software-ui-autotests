import pytest
import NSW.environments.URLs as URLs
import NSW.environments.login_env as login_env
import NSW.environments.forgot_password_env as forgot_password_env


@pytest.mark.login
@pytest.mark.regression
class TestLogin:
    def test_login_url(self, open_login_page):
        """TC-78, TC-86"""
        login_page = open_login_page
        assert login_page._get_current_url() == URLs.LOGIN_URL, 'url is inappropriate'

    def test_login_title_and_description(self, open_login_page):
        """TC-79"""
        login_page = open_login_page
        title = login_page._get_title()
        description = login_page._get_description()
        assert all([title == login_env.LOGIN_TITLE,
                    description == login_env.LOGIN_DESCRIPTION]), 'wrong title'

    def test_login_text_correctness(self, open_login_page):
        """TC-83"""
        login_page = open_login_page
        login_h1_text = login_page.get_login_h1_text()
        login_button_google = login_page.get_text_button_google_login()
        login_button_facebook = login_page.get_text_button_facebook_login()
        login_separator_text = login_page.get_text_separator_login()
        login_title_email = login_page.get_login_title_email()
        login_placeholder_email_text = login_page.get_text_placeholder_email_login()
        login_title_password = login_page.get_login_title_password()
        login_placeholder_password_text = login_page.get_text_placeholder_password_login()
        login_text_forgotpassword = login_page.get_text_forgotpassword()
        login_button_text = login_page.get_text_login_button()
        login_button_createacc_text = login_page.get_text_createacc()
        login_newns = login_page.get_text_newns()
        assert all([login_h1_text == login_env.LOGIN_H1_TEXT,
                    login_button_google == login_env.LOGIN_BUTTON_GOOGLE_TEXT,
                    login_button_facebook == login_env.LOGIN_BUTTON_FB_TEXT,
                    login_separator_text == login_env.LOGIN_SEPARATOR,
                    login_title_email == login_env.LOGIN_EMAIL_TEXT,
                    login_placeholder_email_text == login_env.LOGIN_EMAIL_PLACEHOLDER_TEXT,
                    login_title_password == login_env.LOGIN_PASSWORD_TEXT,
                    login_placeholder_password_text == login_env.LOGIN_PASSWORD_PLACEHOLDER_TEXT,
                    login_text_forgotpassword == login_env.LOGIN_FORGOTPASSWORD_TEXT,
                    login_button_text == login_env.LOGIN_BUTTON_LOGIN_TEXT,
                    login_newns == login_env.LOGIN_NOACC_TEXT,
                    login_button_createacc_text == login_env.LOGIN_CREATE_ACC_TEXT]), 'some text is invalid'

    def test_click_button_login_google(self, open_login_page):
        """TC-84"""
        login_page = open_login_page
        click_log_button = login_page.click_login_button_google()
        assert click_log_button.is_login_google_second_page(), 'Not in second login google page'

    def test_click_button_login_facebook(self, open_login_page):
        """TC-84"""
        login_page = open_login_page
        click_facebook_button = login_page.click_login_button_facebook()
        assert click_facebook_button.is_login_facebook_second_page(), 'Not in second facebook page'

    def test_login_google(self, open_login_page, env):
        """TC-85"""
        login_page = open_login_page
        ucp_licenses = login_page.click_login_button_google().set_email_gg(env.email_google)\
            .click_login_button_google_in_gg().set_password_gg(env.password_google).\
            click_login_button_google_in_gg()
        assert ucp_licenses.is_h1_licenses_displayed(), 'Not logged in with google acc'

    def test_login_facebook(self, open_login_page, env):
        """TC-85"""
        login_page = open_login_page
        ucp_licenses = login_page.click_login_button_facebook().set_email(env.email_facebook).\
            set_password(env.password_facebook).click_login_button_facebook_in_fb()
        assert ucp_licenses.is_h1_licenses_displayed(), 'Not logged in with facebook acc'

    def test_create_account_button(self, open_login_page):
        """TC-87"""
        login_page = open_login_page
        create_acc = login_page.click_create_account_button()
        assert create_acc._get_current_url() == URLs.SIGNUP_URL, 'Not in the registration'

    def test_autofocuse_on_email_field(self, open_login_page, env):
        """TC-92"""
        login_page = open_login_page
        login_page.force_input(env.email)
        value_from_email_field = login_page.get_inputed_value_from_email_field()
        assert value_from_email_field == env.email, 'autofocuse is not set to email field'

    def test_login(self, open_login_page, env):
        """TC-93, TC-12112"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email).set_password(env.password).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_long_valid_email(self, open_login_page, env):
        """TC-94"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.long_valid_email).set_password(env.password).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_invalid_email_and_valid_password(self, open_login_page, env):
        """TC-95"""
        login_page = open_login_page
        login_page.set_email(env.invalid_email).set_password(env.password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_valid_email_and_invalid_password(self, open_login_page, env):
        """TC-96"""
        login_page = open_login_page
        login_page.set_email(env.email).set_password(env.invalid_password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_invalid_email_and_password(self, open_login_page, env):
        """TC-97"""
        login_page = open_login_page
        login_page.set_email(env.invalid_email).set_password(env.invalid_password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_eye_in_password(self, open_login_page, env):
        """TC-98"""
        login_page = open_login_page
        login_page.set_password(env.invalid_password)
        is_password_eye_slashed_by_default = login_page.is_password_eye_slashed()
        is_password_hided_by_default = login_page.is_inputed_password_hided()
        login_page.click_eye()
        is_password_eye_unslashed_after_first_eye_pressing = login_page.is_password_eye_unslashed()
        is_password_shown_after_first_eye_pressing = login_page.is_inputed_password_shown()
        login_page.click_eye()
        is_password_eye_slashed_after_second_eye_pressing = login_page.is_password_eye_slashed()
        is_password_hided_after_second_eye_pressing = login_page.is_inputed_password_hided()
        assert all([is_password_eye_slashed_by_default, is_password_hided_by_default,
                    is_password_eye_unslashed_after_first_eye_pressing, is_password_shown_after_first_eye_pressing,
                    is_password_eye_slashed_after_second_eye_pressing, is_password_hided_after_second_eye_pressing]),\
            'Show password button doesn`t work correctly'

    def test_click_button_login_without_data(self, open_login_page):
        """TC-99"""
        login_page = open_login_page
        login_page.click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_input_sql_injection_in_email_field(self, open_login_page, env):
        """TC-12176"""
        login_page = open_login_page
        login_page.set_email(env.sql_injection_email).set_password(env.password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_input_sql_injection_in_password_field(self, open_login_page, env):
        """TC-12177"""
        login_page = open_login_page
        login_page.set_email(env.email).set_password(env.sql_injection_email).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_password_with_letter_and_numbers(self, open_login_page, env):
        """TC-12139"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email_for_password_letter_and_numbers).\
            set_password(env.password_with_letter_and_numbers).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_high_email_register_login(self, open_login_page, env):
        """TC-12104"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.high_valid_email_register).set_password(env.password).\
            click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 is not displayed'

    def test_low_email_register_login(self, open_login_page, env):
        """TC-12105"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.low_email_register).set_password(env.password).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 is not displayed'

    def test_enter_email_without_dog(self, open_login_page, env):
        """TC-12106"""
        login_page = open_login_page
        login_page.set_email(env.email_without_dog).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_enter_email_without_domain_part(self, open_login_page, env):
        """TC-12107"""
        login_page = open_login_page
        login_page.set_email(env.email_without_domain_part).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_enter_email_with_invalid_domain_part(self, open_login_page, env):
        """TC-12108"""
        login_page = open_login_page
        login_page.set_email(env.email_with_invalid_domain_part).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_enter_email_with_some_dogs(self, open_login_page, env):
        """TC-12109"""
        login_page = open_login_page
        login_page.set_email(env.email_with_some_dogs).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_email_only_numbers(self, open_login_page, env):
        """TC-12110"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email_only_numbers).set_password(
            env.password).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_short_valid_email_only_letters(self, open_login_page, env):
        """TC-12111"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.short_valid_email).set_password(env.password).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_password_with_numbers_letters_and_registers(self, open_login_page, env):
        """TC-12388"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email_for_password_numbers_letters_and_registers).\
            set_password(env.password_with_numbers_letters_and_registers).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_valid_password_only_letters(self, open_login_page, env):
        """TC-12113"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email_for_password_only_letters).\
            set_password(env.password_only_letters).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_password_high_register(self, open_login_page, env):
        """TC-12114"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email_for_password_high_register).\
            set_password(env.password_high_register).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_password_low_register(self, open_login_page, env):
        """TC-12115"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email_for_password_low_register).\
            set_password(env.password_low_register).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_valid_short_password(self, open_login_page, env):
        """TC-12387"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email).set_password(env.password).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_invalid_short_password(self, open_login_page, env):
        """TC-12116"""
        login_page = open_login_page
        login_page.set_password(env.short_invalid_password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_valid_long_password(self, open_login_page, env):
        """TC-12387"""
        login_page = open_login_page
        ucp_subscription = login_page.set_email(env.email_for_long_valid_password).\
            set_password(env.long_password_for_registered_user).click_login_button()
        assert ucp_subscription.is_h1_subscription_displayed(), 'H1 not displayed'

    def test_invalid_long_password(self, open_login_page, env):
        """TC-12118"""
        login_page = open_login_page
        login_page.set_email(env.email).set_password(env.long_invalid_password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_email_with_space(self, open_login_page, env):
        """TC-12120"""
        login_page = open_login_page
        login_page.set_email(env.email_with_space).set_password(env.password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_password_with_space(self, open_login_page, env):
        """TC-12121"""
        login_page = open_login_page
        login_page.set_email(env.email).set_password(env.password_with_space).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_add_only_email(self, open_login_page, env):
        """TC-12123"""
        login_page = open_login_page
        login_page.set_email(env.email).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_add_only_password(self, open_login_page, env):
        """TC-12124"""
        login_page = open_login_page
        login_page.set_password(env.password).click_login_button_error()
        assert all([login_page.is_email_field_red(),
                    login_page.is_error_triangle_displayed(),
                    login_page.is_password_field_red(),
                    login_page.is_error_message_displayed()]), 'Some error is wrong'

    def test_click_forgot_password(self, open_login_page):
        """TC-106"""
        login_page = open_login_page
        forgot_pass = login_page.click_forgot_password_button()
        reg_title = forgot_pass.get_reg_title()
        assert reg_title == forgot_password_env.REG_TITLE, 'Not in forgot password page'
