from NSW.constants import LOCALE


if LOCALE == '':
    REG_TITLE = 'Forgot Password?'
    REG_DESCRIPTION = 'To reset the password, enter the email you used to create a Netpeak Software account, so that' \
                      ' we could send you the rescue link for password recovery.'
    EMAIL_FIELD_NAME = 'Email'
    EMAIL_FIELD_PLACEHOLDER = 'Enter email'
    ERROR_MESSAGE = 'Please enter a valid email'
    RESET_BUTTON_NAME = 'Reset password '
    LOGIN_BUTTON_TITLE = 'Suddenly remembered your password?'
    LOGIN_BUTTON_NAME = 'Log In'


elif LOCALE == 'ru/':
    REG_TITLE = 'Забыли пароль?'
    REG_DESCRIPTION = 'Чтобы сбросить пароль, введите email, который вы использовали при регистрации аккаунта Netpeak' \
                      ' Software. Мы отправим на него письмо со специальной ссылкой для восстановления пароля.'
    EMAIL_FIELD_NAME = 'Email'
    EMAIL_FIELD_PLACEHOLDER = 'Введите email'
    ERROR_MESSAGE = 'Пожалуйста, введите корректный email'
    RESET_BUTTON_NAME = 'Изменить пароль '
    LOGIN_BUTTON_TITLE = 'Внезапно вспомнили пароль?'
    LOGIN_BUTTON_NAME = 'Войти'

elif LOCALE == 'uk/':
    REG_TITLE = 'Забули пароль?'
    REG_DESCRIPTION = 'Щоб скинути пароль, введіть email, який ви використовували під час реєстрації облікового' \
                      ' запису Netpeak Software. Ми надішлемо листа зі спеціальним посиланням для відновлення пароля.'
    EMAIL_FIELD_NAME = 'Email'
    EMAIL_FIELD_PLACEHOLDER = 'Введіть email'
    ERROR_MESSAGE = 'Будь ласка, введіть коректний email'
    RESET_BUTTON_NAME = 'Змінити пароль '
    LOGIN_BUTTON_TITLE = 'Раптом згадали пароль?'
    LOGIN_BUTTON_NAME = 'Увійти'
