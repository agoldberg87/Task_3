import pytest
import allure
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from profile_page import ProfilePage
from data import Locators

class TestProfile:

    @allure.title('Переход по клику на "Личный кабинет"')
    def test_go_to_profile(self, driver, register_user):

        result = register_user()
        
        profile_page = ProfilePage(driver)
        profile_page.login(result["user"]["email"], result["user"]["password"])
        profile_page.go_to_profile()
        
        assert profile_page.wait_for_element_visible(Locators.save_button), "Profile button should be visible on profile page"

    @allure.title('Переход в раздел "История заказов"')
    def test_go_to_order_history(self, driver, register_user):

        result = register_user()
        
        profile_page = ProfilePage(driver)
        try: # если пользователь еще не залогинен, выполняем логин, если нет - идем напрямую дальше
            profile_page.login(result["user"]["email"], result["user"]["password"])
        except:
            pass
        profile_page.go_to_profile()
        
        profile_page.go_to_order_history()
        
        assert profile_page.find_element(Locators.history_div), "History div should be present on order history page"

    @allure.title('Выход из аккаунта')
    def test_logout(self, driver, register_user):

        result = register_user()
        
        profile_page = ProfilePage(driver)
        try: # если пользователь еще не залогинен, выполняем логин, если нет - идем напрямую дальше
            profile_page.login(result["user"]["email"], result["user"]["password"])
        except:
            pass
        profile_page.go_to_profile()
        
        profile_page.logout()
        
        assert profile_page.wait_for_element_visible(Locators.enter_button), "Login button should be visible after logout"