from selenium.webdriver.common.by import By
import allure

from base_page import BasePage
from data import Locators

class ProfilePage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Логин пользователя')
    def login(self, email, password):
        self.load_page(Locators.BASE_URL)
        self.handle_cookie_banner(Locators.cookie_banner)
        self.click_element(Locators.login_button)
        self.fill_field(Locators.email_field, email)
        self.fill_field(Locators.password_field, password)
        self.handle_cookie_banner(Locators.cookie_banner)  
        self.click_element(Locators.enter_button)

    @allure.step('Перейти в личный кабинет')
    def go_to_profile(self):
        self.handle_cookie_banner(Locators.cookie_banner)
        self.wait_for_element_visible(Locators.profile_button)
        self.click_element(Locators.profile_button)


    @allure.step('Перейти в раздел "История заказов"')
    def go_to_order_history(self):
        self.handle_cookie_banner(Locators.cookie_banner)
        self.click_element(Locators.history_button)
        self.find_element(Locators.history_div)

    @allure.step('Выйти из аккаунта')
    def logout(self):
        self.handle_cookie_banner(Locators.cookie_banner)
        self.click_element(Locators.logout_button)