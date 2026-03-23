from selenium.webdriver.common.by import By

class Locators():

    BASE_URL = 'https://stellarburgers.education-services.ru/'
    FORGOT_PASSWORD_URL = BASE_URL + 'forgot-password'
    RESET_PASSWORD_URL = BASE_URL + 'reset-password'
    FEED_URL = BASE_URL + 'feed'

    login_button = (By.XPATH, '//button[text()="Войти в аккаунт"]')
    enter_button = (By.XPATH, '//button[text()="Войти"]')
    hide_password_button = (By.XPATH, '//div[@class="input__icon input__icon-action"]')
    profile_button = (By.XPATH, '//p[text()="Личный Кабинет"]')
    history_button = (By.XPATH, '//a[text()="История заказов"]')
    logout_button = (By.XPATH, '//button[text()="Выход"]')
    save_button = (By.XPATH, '//button[text()="Сохранить"]')
    constructor_button = (By.XPATH, '//p[text()="Конструктор"]')
    feed_button = (By.XPATH, '//p[text()="Лента Заказов"]')
    order_button = (By.XPATH, '//button[text()="Оформить заказ"]')

    email_field = (By.NAME, 'name')
    password_field = (By.NAME, 'Пароль')
    forgot_password = (By.XPATH, '//a[text()="Восстановить пароль"]')
    reset_password_button = (By.XPATH, '//button[text()="Восстановить"]')

    reset_password_title = (By.XPATH, '//h2[text()="Восстановление пароля"]')
    history_div = (By.CLASS_NAME, "OrderHistory_orderHistory__qy1VB")
    history_list = (By.CLASS_NAME, "OrderHistory_profileList__374GU")
    
    highlight_border_css = "2px solid var(--colors-interface-accent)"
    cookie_banner = (By.CLASS_NAME, "App_CookieConsent__1yUIN")
    
    ingredient = (By.CLASS_NAME, "BurgerIngredient_ingredient__1TVf6")
    ingredient_details = (By.CLASS_NAME, "Modal_modal__contentBox__sCy8X")
    ingredient_details_close_button = (By.CLASS_NAME, "Modal_modal__close_modified__3V5XS")
    ingredient_burger_section = (By.CLASS_NAME, "BurgerIngredients_ingredients__list__2A-mT")
    ingredient_counter = (By.CLASS_NAME, "counter_counter__num__3nue1")

    order_section = (By.CLASS_NAME, "BurgerConstructor_basket__list__l9dp_")
    order_number = (By.CLASS_NAME, "Modal_modal__title_shadow__3ikwq")

    feed_order_item = (By.CLASS_NAME, "OrderHistory_listItem__2x95r")
    feed_in_progress = (By.CLASS_NAME, "OrderFeed_orderListReady__1YFem")
    feed_order_details = (By.CLASS_NAME, "Modal_orderBox__1xWdi")
    feed_total_counter = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']")
    feed_today_counter = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']")