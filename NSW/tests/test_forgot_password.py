import pytest

import NSW.environments.URLs as URLs
import NSW.environments.forgot_password_env as forgot_password_env
import NSW.environments.login_env as login_env


@pytest.mark.forgot_password
@pytest.mark.regression
class TestForgotPasswordPage:

    def test_text_correctness(self, open_forgot_password_page):
        """TC-12333"""
        forgot_password_page = open_forgot_password_page
        reg_title = forgot_password_page.get_reg_title()
        reg_description = forgot_password_page.get_reg_description()
        email_field_name = forgot_password_page.get_email_field_name()
        email_field_placeholder = forgot_password_page.get_email_field_placeholder()
        reset_button_name = forgot_password_page.get_reset_button_name()
        login_button_title = forgot_password_page.get_login_button_title()
        login_button_name = forgot_password_page.get_login_button_name()
        assert all([reg_title == forgot_password_env.REG_TITLE,
                    reg_description == forgot_password_env.REG_DESCRIPTION,
                    email_field_name == forgot_password_env.EMAIL_FIELD_NAME,
                    email_field_placeholder == forgot_password_env.EMAIL_FIELD_PLACEHOLDER,
                    reset_button_name == forgot_password_env.RESET_BUTTON_NAME,
                    login_button_title == forgot_password_env.LOGIN_BUTTON_TITLE,
                    login_button_name == forgot_password_env.LOGIN_BUTTON_NAME]), 'some text is invalid'

    def test_login_link_pressing(self, open_forgot_password_page, create_login_page):
        """"TC-4347"""
        forgot_password_page = open_forgot_password_page
        forgot_password_page.press_login_link()
        login_page = create_login_page
        login_h1 = login_page.get_login_h1_text()
        assert login_h1 == login_env.LOGIN_H1_TEXT, 'login link doesn`t work'

    def test_email_pulling_from_login_page(self, open_login_page, env):
        """TC-4348"""
        login_page = open_login_page
        login_page.set_email(env.email)
        forgot_password_page = login_page.click_forgot_password_button()
        assert env.email == forgot_password_page.get_email_from_email_field(), \
            'email from forgot password isn`t equal to email entered on login page'

    def test_url_correctness(self, open_forgot_password_page):
        """TC-4349"""
        forgot_password_page = open_forgot_password_page
        current_url = forgot_password_page._get_current_url()
        assert current_url == URLs.FORGOT_PASSWORD_PAGE_URL, 'url is incorrect'

    def test_invalid_email_input_when_unauthorized(self, open_forgot_password_page, env):
        """TC-4354"""
        forgot_password_page = open_forgot_password_page
        forgot_password_page.input_email(env.invalid_email).press_reset_button()
        error_message = forgot_password_page.get_error_message()
        assert all([error_message == forgot_password_env.ERROR_MESSAGE,
                    forgot_password_page.is_error_triangle_present(),
                    forgot_password_page.is_red_highlighting_present()]), 'error message or error highlighting is wrong'

    def test_invalid_email_input_when_authorized(self, log_in, open_forgot_password_page, env):
        """TC-4354"""
        forgot_password_page = open_forgot_password_page
        forgot_password_page.input_email(env.invalid_email).press_reset_button()
        error_message = forgot_password_page.get_error_message()
        assert all([error_message == forgot_password_env.ERROR_MESSAGE,
                    forgot_password_page.is_error_triangle_present(),
                    forgot_password_page.is_red_highlighting_present()]), 'error message or error highlighting is wrong'

    def test_2_times_resetting_before_24_hours_expired(self, open_forgot_password_page, env):
        """TC-4355"""
        forgot_password_page = open_forgot_password_page
        forgot_password_page.input_email(env.registered_email)
        forgot_password_page.press_reset_button()
        forgot_password_page.wait_until_url_not_to_be_forgot_password()
        forgot_password_page._back()
        forgot_password_page.input_email(env.registered_email)
        forgot_password_page.press_reset_button()
        assert forgot_password_page.is_url_to_be_resetting_send_email(), 'url after 2nd resetting before 24 hours' \
                                                                         ' expired is wrong'

    def test_js_injection_input(self, create_login_page):
        """TC-4358"""
        login_page = create_login_page
        url_with_js_status_code = login_page._get_url_status_code(URLs.CHECK_EMAIL_WITH_JS_INJECTION)
        assert url_with_js_status_code == 403, 'status code is not 403'

    def test_open_url_when_unauthorized(self, open_forgot_password_page, env):
        """TC-4359"""
        forgot_password_page = open_forgot_password_page
        inputed_email = forgot_password_page.get_email_from_email_field()
        assert all([forgot_password_page._get_current_url() == URLs.FORGOT_PASSWORD_PAGE_URL,
                    inputed_email == env.blank_input]), \
            'url is incorrect or email field is not blank'

    def test_open_url_when_authorized(self, log_in, open_forgot_password_page, create_main_page):
        """TC-4360, TC-4361"""
        forgot_password_page = open_forgot_password_page
        inputed_email = forgot_password_page.get_email_from_email_field()
        main_page = create_main_page
        authorized_user_email = main_page.open_user_dropdown_menu().get_user_email()
        assert all([forgot_password_page._get_current_url() == URLs.FORGOT_PASSWORD_PAGE_URL,
                    inputed_email == authorized_user_email]), \
            'url is incorrect or email field is blank or wrong'

    def test_email_changing(self, log_in, open_forgot_password_page, env):
        """TC-4362"""
        forgot_password_page = open_forgot_password_page
        forgot_password_page.input_email(env.registered_email)
        inputed_email = forgot_password_page.get_email_from_email_field()
        assert inputed_email == env.registered_email, 'email can`t be changed'

    def test_login_button_when_authorized(self, log_in, open_forgot_password_page):
        """TC-4363"""
        forgot_password_page = open_forgot_password_page
        assert not forgot_password_page.is_login_button_present(), 'login button is still present'

    def test_change_button_pressing(self, open_forgot_password_page, env):
        """TC-4365"""
        forgot_password_page = open_forgot_password_page
        forgot_password_page.input_email(env.registered_email)
        forgot_password_page.is_user_logged_out(), 'user is not logged out'


