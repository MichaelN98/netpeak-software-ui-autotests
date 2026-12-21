import json
import os

from dotenv import load_dotenv

import pytest
import NSW.environments.URLs as URLs
from NSW.page_objects.checker_page import CheckerPage
from NSW.page_objects.main_page import MainPage
from NSW.page_objects.popup_login import PopUpLogin
from NSW.page_objects.popup_signup_first_page import PopUpSignUpFirstPage
from NSW.page_objects.popup_signup_second_page import PopUpSignUpSecondPage
from NSW.page_objects.popup_signup_third_page import PopUpSignUpThirdPage
from NSW.page_objects.pricing_page import PricingPage

from NSW.page_objects.signup_first_page import SignupFirstPage
from NSW.page_objects.signup_second_page import SignupSecondPage
from NSW.page_objects.signup_third_page import SignupThirdPage
from NSW.page_objects.spider_page import SpiderPage
from NSW.page_objects.typ_for_new_user import ThankYouPageForNewUser
from NSW.page_objects.typ_for_old_user import ThankYouPageForOldUser
from NSW.page_objects.ucp_licenses import UcpLicenses
from NSW.utilities.confiquration import Configuration
from NSW.constants import ROOT_DIR
from NSW.page_objects.login_page import LoginPage
from NSW.page_objects.forgot_password_page import ForgotPasswordPage
from NSW.utilities.driver_factory import DriverFactory

load_dotenv(os.path.join(os.path.dirname(ROOT_DIR), '.env'))


@pytest.fixture(scope='session', autouse=True)
def env():
    with open(f'{ROOT_DIR}/configuration/config.json', 'r') as file:
        env_dict = json.loads(file.read())
    # Secrets (accounts, passwords, payment data, session cookie) are not stored in the repo.
    # Any config key can be overridden by an environment variable with the same name in UPPER_CASE,
    # e.g. EMAIL, PASSWORD, EMAIL_BUY. See .env.example.
    for key in env_dict:
        value = os.getenv(key.upper())
        if value is not None:
            env_dict[key] = value
    return Configuration(**env_dict)


def pytest_addoption(parser):
    parser.addoption('--browser_id', action='store', default=1, help='Set browser id')
    parser.addoption('--env', action='store', help='Env')


@pytest.fixture()
def create_driver(env):
    driver = DriverFactory.create_driver(driver_id=env.browser_id)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture()
def open_login_page(create_driver):
    create_driver.get(URLs.LOGIN_URL)
    return LoginPage(create_driver)


@pytest.fixture()
def open_login_popup(create_driver, open_pricing_page):
    pricing_page = open_pricing_page
    # main_page._accept_cookies()
    pricing_page.click_login_in_header()
    return PopUpLogin(create_driver)


@pytest.fixture()
def create_login_page(create_driver):
    return LoginPage(create_driver)


@pytest.fixture()
def open_ucp_licenses_page(create_driver):
    create_driver.get(URLs.UCP_LICENSES_PAGE_URL)
    return UcpLicenses(create_driver)


@pytest.fixture()
def create_main_page(create_driver):
    return MainPage(create_driver)


@pytest.fixture()
def create_ucp_licenses_page(create_driver):
    return UcpLicenses(create_driver)


@pytest.fixture()
def log_in(create_driver, open_login_page, env):
    login_page = open_login_page
    login_page.login(env.email_buy, env.password)
    login_page.wait_until_url_to_be_ucp_subscriptions()


@pytest.fixture()
def open_signup_page(create_driver):
    create_driver.get(URLs.SIGNUP_URL)
    signup_page = SignupFirstPage(create_driver)
    # signup_page._accept_cookies()
    return signup_page


@pytest.fixture()
def open_signup_second_page(create_driver, open_signup_page):
    if not open_signup_page.is_en_user():
        open_signup_page.press_email_signup_button()
    else:
        open_signup_page.mark_terms_checkbox().mark_policy_checkbox().press_email_signup_button()
    return SignupSecondPage(create_driver)


@pytest.fixture()
def open_signup_third_page(create_driver, open_signup_second_page):
    signup_second_page = open_signup_second_page
    signup_second_page._accept_cookies()
    free_email = signup_second_page.generate_free_email()
    signup_second_page.input_email(free_email).press_continue_button() \
        .input_email_verification_code(signup_second_page.get_email_verification_code(free_email))
    return SignupThirdPage(create_driver)


@pytest.fixture()
def open_signup_first_page_popup(create_driver, open_pricing_page):
    pricing_page = open_pricing_page
    # main_page._accept_cookies()
    pricing_page.click_free_download_in_header()
    return PopUpSignUpFirstPage(create_driver)


@pytest.fixture()
def open_signup_second_page_popup(create_driver, open_signup_first_page_popup):
    signup_first_page_popup = open_signup_first_page_popup
    signup_first_page_popup.mark_terms_checkbox().mark_policy_checkbox().press_email_signup_button()
    return PopUpSignUpSecondPage(create_driver)


@pytest.fixture()
def open_signup_third_page_popup(create_driver, open_signup_second_page_popup):
    signup_second_page_popup = open_signup_second_page_popup
    free_email = signup_second_page_popup.generate_free_email()
    signup_second_page_popup.input_email(free_email).press_continue_button() \
        .input_email_verification_code(signup_second_page_popup.get_email_verification_code(free_email))
    return PopUpSignUpThirdPage(create_driver)


@pytest.fixture()
def open_forgot_password_page(create_driver):
    create_driver.get(URLs.FORGOT_PASSWORD_PAGE_URL)
    return ForgotPasswordPage(create_driver)


@pytest.fixture()
def open_pricing_page(create_driver):
    create_driver.get(URLs.PRICING_URL)
    return PricingPage(create_driver)


@pytest.fixture()
def open_main_page(create_driver):
    create_driver.get(URLs.MAIN_URL)
    return MainPage(create_driver)


@pytest.fixture()
def open_spider_page(create_driver):
    create_driver.get(URLs.SPIDER_URL)
    return SpiderPage(create_driver)


@pytest.fixture()
def open_checker_page(create_driver):
    create_driver.get(URLs.CHECKER_URL)
    return CheckerPage(create_driver)


@pytest.fixture()
def open_typ_for_new_user(create_driver):
    create_driver.get(URLs.THANK_YOU_DOWNLOAD_PAGE_URL)
    return ThankYouPageForNewUser(create_driver)


@pytest.fixture()
def open_typ_for_old_user(create_driver):
    create_driver.get(URLs.THANK_YOU_PRODUCT_SYNCHRO_PAGE_URL)
    return ThankYouPageForOldUser(create_driver)
