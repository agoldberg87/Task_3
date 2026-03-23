import pytest
import allure
import time
import sys
import os
from user import UserAPI
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from password import PasswordPage
from data import Locators

class TestPassword:

    @allure.title('Переход на страницу восстановления пароля')
    def test_forgot_password_page(self, driver):
        password_page = PasswordPage(driver)
        password_page.go_to_forgot_password_page()
        
        assert driver.current_url == Locators.FORGOT_PASSWORD_URL

    
    @allure.title('Восстановление пароля')
    def test_reset_password(self, driver):
        password_page = PasswordPage(driver)
        user_api = UserAPI()
        password_page.reset_password(user_api.generate_random_email())
        
        assert driver.current_url == Locators.RESET_PASSWORD_URL

    @allure.title('Клик по кнопке показать/скрыть пароль делает поле активным')
    def test_password_visibility_toggle_activates_field(self, driver):
        password_page = PasswordPage(driver)
        password_page.load_page(Locators.BASE_URL)
        password_page.handle_cookie_banner(Locators.cookie_banner)
        password_page.click_element(Locators.login_button)
        password_page.wait_for_element_visible(Locators.password_field)
        password_page.wait_for_element_visible(Locators.hide_password_button)
        password_page.toggle_password_visibility()
        
        time.sleep(1) # добавлено для Chrome, т.к. он обрабатывает код медленнее
        
        assert password_page.is_element_active(Locators.password_field), "Поле пароля должно стать активным после клика на кнопку показать/скрыть"