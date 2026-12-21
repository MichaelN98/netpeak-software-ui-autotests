# Netpeak Software — UI test automation

End-to-end UI test suite for [netpeaksoftware.com](https://netpeaksoftware.com) (account, sign-up and purchase flows), built with **Python, Selenium WebDriver and pytest** using the **Page Object** pattern and **Allure** reporting.

> Built while working at Netpeak Software and published with the company's permission. Credentials, payment data and internal hosts have been removed; the suite runs against Netpeak's staging environment and needs your own test accounts to execute.

## What is covered

**343 automated tests** across the key user journeys:

| Area | Tests | What is checked |
|---|---:|---|
| Pricing & checkout | 119 | Plans and prices, plan switching, Stripe payment form, purchase flow, licences and subscriptions in the user control panel |
| Sign-up page (3 steps) | 61 | Email validation, email verification code (timing, resend, invalid codes), password rules, localisation |
| Sign-up pop-up (3 steps) | 65 | Same scenarios in the modal sign-up flow |
| Login page | 40 | Valid/invalid credentials, field validation, Google / Facebook login, error states |
| Login pop-up | 45 | Modal login flow and its validation |
| Forgot password | 13 | Reset request, validation, navigation |
| Thank-you pages | (in flows above) | Post-signup and post-purchase pages for new and existing users |

Negative and boundary testing is a large part of the suite: invalid and malformed emails, very short and very long values, non-ASCII input, SQL-injection strings, case sensitivity, spaces, restricted characters, and behaviour for EN vs non-EN IP users.

## Tech stack

- Python 3, **pytest** (fixtures, markers, parametrisation)
- **Selenium 4** + webdriver-manager (Chrome, Firefox, Edge)
- **Allure** reports
- MySQL connector — reads the staging DB to generate unique test users
- Gmail page object to fetch email verification codes
- python-dotenv for secrets

## Project structure

```
NSW/
├── configuration/config.json   # non-secret test data (secrets come from .env)
├── conftest.py                 # fixtures: driver, pages, logged-in states, config loading
├── constants.py                # base URL, paths
├── environments/               # URLs and expected UI texts per page and locale
├── helpers/                    # small UI helpers (scrolling, …)
├── page_objects/               # ~30 Page Objects: login, sign-up, pricing, Stripe, UCP, Gmail, …
├── tests/                      # test modules, grouped by page / flow
└── utilities/
    ├── driver_factory.py       # browser selection
    └── web_ui/base_page.py     # BasePage: waits, actions, assertions, DB helper
pytest.ini                      # markers
requirements.txt
```

## Running

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env            # fill in test accounts, DB access, payment test data
pytest                          # all tests
pytest -m login                 # one area: login, signup, signup_popup, forgot_password, thank_you, pricing
pytest --alluredir=allure-results && allure serve allure-results
```

Browser is chosen with `browser_id` in `config.json` (1 – Chrome, 2 – Firefox, 3 – Edge).

Notes:
- Sign-up tests require a VPN (the site applies IP-based restrictions).
- Pricing tests buy a plan, so `EMAIL_BUY` must point to a fresh test user.
