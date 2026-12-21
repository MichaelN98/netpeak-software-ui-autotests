from NSW.constants import DOMAIN, LOCALE

SIGNUP_URL = DOMAIN + LOCALE + 'signup'
SIGNUP_SECOND_PAGE_URL = SIGNUP_URL + '/email'
SIGNUP_THIRD_PAGE_URL = SIGNUP_URL + '/password'
SIGNUP_FIRST_PAGE_POPUP_URL = DOMAIN + LOCALE + 'pricing?auth=signup'
SIGNUP_SECOND_PAGE_POPUP_URL = DOMAIN + LOCALE.rstrip('/') + 'pricing?auth=signupEmail'
SIGNUP_THIRD_PAGE_POPUP_URL = DOMAIN + LOCALE.rstrip('/') + 'pricing?auth=signupPassword'
TERMS_OF_USE_PAGE_URL = DOMAIN + LOCALE + 'terms-of-use'
PRIVACY_POLICY_PAGE_URL = DOMAIN + LOCALE + 'privacy-policy'
LOGIN_URL = DOMAIN + LOCALE + 'login'
LOGIN_POPUP_URL = DOMAIN + LOCALE.rstrip('/') + 'pricing?auth=login'
GOOGLE_LOGIN_URL = 'https://accounts.google.com/v3/signin/'
FACEBOOK_LOGIN_URL = 'https://www.facebook.com/login.php'
PRICING_URL = DOMAIN + LOCALE + 'pricing'
VERIFICATION_EMAIL_CODE_PAGE_URL = DOMAIN + LOCALE + 'acp/verification-code'
THANK_YOU_DOWNLOAD_PAGE_URL = DOMAIN + LOCALE + 'thank-you-download'
THANK_YOU_PRODUCT_SYNCHRO_PAGE_URL = DOMAIN + LOCALE + 'thank-you-product-synchro'
LICENCES_PAGE_URL = DOMAIN + LOCALE + 'ucp/licenses'
MAIN_URL = DOMAIN + LOCALE
SPIDER_URL = DOMAIN + LOCALE + 'spider'
CHECKER_URL = DOMAIN + LOCALE + 'checker'
FORGOT_PASSWORD_PAGE_URL = DOMAIN + LOCALE + 'forgot-password'
RESETTING_SEND_EMAIL_PAGE_URL = DOMAIN + LOCALE + 'resetting/send-email'
CHECK_EMAIL_WITH_JS_INJECTION = DOMAIN + LOCALE + \
                                '/resetting/check-email?email=>&lt;img src==xx onerror=alert(document.domain)>'
UCP_SUBSCRIPTIONS_PAGE_URL = DOMAIN + LOCALE + 'ucp/subscriptions'
UCP_LICENSES_PAGE_URL = DOMAIN + LOCALE + 'ucp/licenses'
GMAIL_PAGE_URL = 'https://mail.google.com/'
SUPPORT_PAGE_URL = 'https://support.netpeaksoftware.com/'
SUPPORT_MAIL_LINK = 'mailto:customercare@netpeaksoftware.com'
SALES_MAIL_LINK = 'mailto:sales@netpeaksoftware.com'

if LOCALE == 'uk/':
    CONTACT_US_URL = 'https://netpeaksoftware.com/ru/contact'
else:
    CONTACT_US_URL = 'https://netpeaksoftware.com/' + LOCALE + 'contact'
