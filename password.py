from selenium.webdriver.common.by import By
import random
import allure

from base_page import BasePage
from data import Locators

class PasswordPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Перейти на страницу восстановления пароля')
    def go_to_forgot_password_page(self):
        self.load_page(Locators.BASE_URL)
        self.handle_cookie_banner(Locators.cookie_banner)
        self.click_element(Locators.login_button)
        self.click_element(Locators.forgot_password)
        self.wait_for_element_visible(Locators.email_field)


    @allure.step('Восстановить пароль')
    def reset_password(self, email):
        self.go_to_forgot_password_page()
        self.fill_field(Locators.email_field, email)
        self.click_element(Locators.reset_password_button)

        # добавлено для Chrome, т.к. он обрабатывает код медленнее
        self.wait_for_url_change(Locators.FORGOT_PASSWORD_URL, timeout=10)
        self.wait_for_element_visible(Locators.reset_password_title, timeout=10)

    @allure.step('Кликнуть на кнопку показать/скрыть пароль')
    def toggle_password_visibility(self):
        self.click_element(Locators.hide_password_button)

