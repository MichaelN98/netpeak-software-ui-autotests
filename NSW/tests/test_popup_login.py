import pytest
import NSW.environments.URLs as URLs
import NSW.environments.login_env as login_env
from NSW.environments import forgot_password_env


@pytest.mark.login
@pytest.mark.regression
class TestLoginPopUp:
    def test_login_popup_url(self, open_login_popup):
        """TC-12390"""
        login_popup = open_login_popup
        assert login_popup._get_current_url() == URLs.LOGIN_POPUP_URL, 'url is inappropriate'

    def test_login_popup_text_correctness(self, open_login_popup):
        """	TC-12392"""
        login_popup = open_login_popup
        login_h1_text = login_popup.get_login_h1_text()
        login_button_google = login_popup.get_text_button_google_login()
        login_button_facebook = login_popup.get_text_button_facebook_login()
        login_separator_text = login_popup.get_text_separator_login()
        login_title_email = login_popup.get_login_title_email()
        login_placeholder_email_text = login_popup.get_text_placeholder_email_login()
        login_title_password = login_popup.get_login_title_password()
        login_placeholder_password_text = login_popup.get_text_placeholder_password_login()
        login_text_forgotpassword = login_popup.get_text_forgotpassword()
        login_button_text = login_popup.get_text_login_button()
        login_button_createacc_text = login_popup.get_text_createacc()
        login_newns = login_popup.get_text_newns()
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

    def test_click_button_login_google(self, open_login_popup):
        """TC-12393"""
        login_popup = open_login_popup
        click_log_button = login_popup.click_login_button_google()
        assert click_log_button.is_login_google_second_page(), 'Not in second login google page'

    def test_click_button_login_facebook(self, open_login_popup):
        """TC-12393"""
        login_popup = open_login_popup
        click_facebook_button = login_popup.click_login_button_facebook()
        assert click_facebook_button.is_login_facebook_second_page(), 'Not in second facebook page'

    # def test_login_google(self, open_login_popup, env):
    #     """TC-12394"""
    #     login_popup = open_login_popup
    #     ucp_licenses = login_popup.click_login_button_google().set_email_gg(env.email_google)\
    #         .click_login_button_google_in_gg().set_password_gg(env.password_google).\
    #         click_login_button_google_in_gg()
    #     assert ucp_licenses.is_h1_licenses_displayed(), 'Not logged in with google acc'

    # def test_login_facebook(self, open_login_popup, env):
    #     """TC-12394"""
    #     login_popup = open_login_popup
    #     ucp_licenses = login_popup.click_login_button_facebook().set_email(env.email_facebook).\
    #         set_password(env.password_facebook).click_login_button_facebook_in_fb()
    #     assert ucp_licenses.is_h1_licenses_displayed(), 'Not logged in with facebook acc'

    def test_create_account_button(self, open_login_popup):
        """TC-12396"""
        login_popup = open_login_popup
        create_acc = login_popup.click_create_account_button()
        assert create_acc._get_current_url() == URLs.SIGNUP_FIRST_PAGE_POPUP_URL, 'Not in the registration'

    def test_autofocuse_on_email_field(self, open_login_popup, env):
        """TC-12400"""
        login_popup = open_login_popup
        login_popup.force_input(env.email)
        value_from_email_field = login_popup.get_inputed_value_from_email_field()
        assert value_from_email_field == env.email, 'autofocuse is not set to email field'

    def test_login(self, open_login_popup, env):
        """TC-12401, TC-12431"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email).set_password(env.password).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_long_valid_email(self, open_login_popup, env):
        """TC-12402"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.long_valid_email).set_password(env.password).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_invalid_email_and_valid_password(self, open_login_popup, env):
        """TC-12403"""
        login_popup = open_login_popup
        login_popup.set_email(env.invalid_email).set_password(env.password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_valid_email_and_invalid_password(self, open_login_popup, env):
        """TC-12404"""
        login_popup = open_login_popup
        login_popup.set_email(env.email).set_password(env.invalid_password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_invalid_email_and_password(self, open_login_popup, env):
        """TC-12405"""
        login_popup = open_login_popup
        login_popup.set_email(env.invalid_email).set_password(env.invalid_password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_eye_in_password(self, open_login_popup, env):
        """TC-12406"""
        login_popup = open_login_popup
        login_popup.set_password(env.invalid_password)
        is_password_eye_slashed_by_default = login_popup.is_password_eye_slashed()
        is_password_hided_by_default = login_popup.is_inputed_password_hided()
        login_popup.click_eye()
        is_password_eye_unslashed_after_first_eye_pressing = login_popup.is_password_eye_unslashed()
        is_password_shown_after_first_eye_pressing = login_popup.is_inputed_password_shown()
        login_popup.click_eye()
        is_password_eye_slashed_after_second_eye_pressing = login_popup.is_password_eye_slashed()
        is_password_hided_after_second_eye_pressing = login_popup.is_inputed_password_hided()
        assert all([is_password_eye_slashed_by_default, is_password_hided_by_default,
                    is_password_eye_unslashed_after_first_eye_pressing, is_password_shown_after_first_eye_pressing,
                    is_password_eye_slashed_after_second_eye_pressing, is_password_hided_after_second_eye_pressing]),\
            'Show password button doesn`t work correctly'

    def test_click_button_login_without_data(self, open_login_popup):
        """TC-12407"""
        login_popup = open_login_popup
        login_popup.click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_input_sql_injection_in_email_field(self, open_login_popup, env):
        """TC-12443"""
        login_popup = open_login_popup
        login_popup.set_email(env.sql_injection_email).set_password(env.password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_input_sql_injection_in_password_field(self, open_login_popup, env):
        """TC-12444"""
        login_popup = open_login_popup
        login_popup.set_email(env.email).set_password(env.sql_injection_email).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_password_with_letter_and_numbers(self, open_login_popup, env):
        """TC-12442"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email_for_password_letter_and_numbers).\
            set_password(env.password_with_letter_and_numbers).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_high_email_register_login(self, open_login_popup, env):
        """TC-12423"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.high_valid_email_register).set_password(env.password).\
            click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_low_email_register_login(self, open_login_popup, env):
        """TC-12424"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.low_email_register).set_password(env.password).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_enter_email_without_dog(self, open_login_popup, env):
        """TC-12425"""
        login_popup = open_login_popup
        login_popup.set_email(env.email_without_dog).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_enter_email_without_domain_part(self, open_login_popup, env):
        """TC-12426"""
        login_popup = open_login_popup
        login_popup.set_email(env.email_without_domain_part).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_enter_email_with_invalid_domain_part(self, open_login_popup, env):
        """TC-12427"""
        login_popup = open_login_popup
        login_popup.set_email(env.email_with_invalid_domain_part).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_enter_email_with_some_dogs(self, open_login_popup, env):
        """TC-12428"""
        login_popup = open_login_popup
        login_popup.set_email(env.email_with_some_dogs).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_email_only_numbers(self, open_login_popup, env):
        """TC-12429"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email_only_numbers).set_password(
            env.password).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_short_valid_email_only_letters(self, open_login_popup, env):
        """TC-12430"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.short_valid_email).set_password(env.password).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_password_with_numbers_letters_and_registers(self, open_login_popup, env):
        """TC-12448"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email_for_password_numbers_letters_and_registers).\
            set_password(env.password_with_numbers_letters_and_registers).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_valid_password_only_letters(self, open_login_popup, env):
        """TC-12432"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email_for_password_only_letters).\
            set_password(env.password_only_letters).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_password_high_register(self, open_login_popup, env):
        """TC-12433"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email_for_password_high_register).\
            set_password(env.password_high_register).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_password_low_register(self, open_login_popup, env):
        """TC-12434"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email_for_password_low_register).\
            set_password(env.password_low_register).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_valid_short_password(self, open_login_popup, env):
        """TC-12447"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email).set_password(env.password).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_invalid_short_password(self, open_login_popup, env):
        """TC-12435"""
        login_popup = open_login_popup
        login_popup.set_password(env.short_invalid_password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_valid_long_password(self, open_login_popup, env):
        """TC-12436"""
        login_popup = open_login_popup
        main_page = login_popup.set_email(env.email_for_long_valid_password).\
            set_password(env.long_password_for_registered_user).click_login_button()
        assert main_page.is_logged_header_displayed(), 'Logged header is not displayed'

    def test_invalid_long_password(self, open_login_popup, env):
        """TC-12437"""
        login_popup = open_login_popup
        login_popup.set_email(env.email).set_password(env.long_invalid_password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_email_with_space(self, open_login_popup, env):
        """TC-12438"""
        login_popup = open_login_popup
        login_popup.set_email(env.email_with_space).set_password(env.password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_password_with_space(self, open_login_popup, env):
        """TC-12439"""
        login_popup = open_login_popup
        login_popup.set_email(env.email).set_password(env.password_with_space).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_add_only_email(self, open_login_popup, env):
        """TC-12440"""
        login_popup = open_login_popup
        login_popup.set_email(env.email).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_add_only_password(self, open_login_popup, env):
        """TC-12441"""
        login_popup = open_login_popup
        login_popup.set_password(env.password).click_login_button()
        assert all([login_popup.is_email_field_red(),
                    login_popup.is_error_triangle_displayed(),
                    login_popup.is_password_field_red(),
                    login_popup.is_error_message_displayed()]), 'Some error is wrong'

    def test_login_popup_in_header_pricing(self, open_pricing_page, env):
        """TC-12449"""
        pricing_page = open_pricing_page.click_login_in_header().set_email(env.email).set_password(env.password).\
            click_login_button()
        assert all([pricing_page.is_logged_header_displayed(), pricing_page.is_title_of_cards_displayed]), \
            'Not logged in Pricing page'

    # сейчас на наксте логин через url /login
    # def test_login_popup_in_header_main(self, open_main_page, env):
    #     """TC-12450"""
    #     main_page = open_main_page.click_login_in_header().set_email(env.email).set_password(env.password).\
    #         click_login_button()
    #     assert all([main_page.is_logged_header_displayed(), main_page.is_logged_main_displayed()]), \
    #         'Not logged in Main page'

    # сейчас на наксте логин через url /login
    # def test_login_popup_in_header_spider(self, open_spider_page, env):
    #     """TC-12451"""
    #     spider_page = open_spider_page.click_login_in_header().set_email(env.email).set_password(env.password).\
    #         click_login_button()
    #     assert all([spider_page.is_logged_header_displayed(), spider_page.is_logged_spider_displayed()]), \
    #         'Not logged in Spider page'

    # сейчас на наксте логин через url /login
    # def test_login_popup_in_header_checker(self, open_checker_page, env):
    #     """TC-12452"""
    #     checker_page = open_checker_page.click_login_in_header().set_email(env.email).set_password(env.password).\
    #         click_login_button()
    #     assert all([checker_page.is_logged_header_displayed(), checker_page.is_logged_checker_displayed()]), \
    #         'Not logged in Checker page'

    def test_click_forgot_password(self, open_login_popup):
        """TC-12414"""
        login_popup = open_login_popup
        forgot_pass = login_popup.click_forgot_password_button()
        reg_title = forgot_pass.get_reg_title()
        assert reg_title == forgot_password_env.REG_TITLE, 'Not in forgot password page'

    def test_cross_clicking(self, open_login_popup):
        """TC-12453"""
        login_popup = open_login_popup
        url = login_popup.press_on_the_cross()._get_current_url()
        assert url == URLs.PRICING_URL, 'cross button doesn`t work correctly'

    def test_escape_clicking(self, open_login_popup):
        """TC-12455"""
        login_popup = open_login_popup
        url = login_popup.press_escape_button()._get_current_url()
        assert url == URLs.PRICING_URL, 'escape button doesn`t work correctly'
