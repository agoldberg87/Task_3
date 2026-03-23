import pytest
import allure
import time
import random
from constructor_page import ConstructorPage
from profile_page import ProfilePage
from data import Locators


class TestConstructorNavigation:
    
    @allure.title('Переход по клику на "Конструктор"')
    def test_navigate_to_constructor(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.load_page(Locators.BASE_URL)
        constructor_page.go_to_constructor()
        assert driver.current_url == Locators.BASE_URL

    @allure.title('Переход по клику на "Лента заказов"')
    def test_navigate_to_feed(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.load_page(Locators.BASE_URL)
        constructor_page.go_to_feed()
        
        assert driver.current_url == Locators.FEED_URL

    @allure.title('Клик на случайный ингредиент')
    def test_click_ingredient(self, driver):
        constructor_page = ConstructorPage(driver)
        
        constructor_page.go_to_constructor()
        random_ingredient = constructor_page.get_random_ingredient()
        constructor_page.click_element_with_scroll(random_ingredient)

        assert constructor_page.is_element_visible(Locators.ingredient_details)

    
    @allure.title('Закрыть информацию об ингредиенте')
    def test_close_ingredient_details(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.load_page(Locators.BASE_URL)
        constructor_page.go_to_constructor()
        random_ingredient = constructor_page.get_random_ingredient()
        constructor_page.click_element_with_scroll(random_ingredient)

        constructor_page.click_element(Locators.ingredient_details_close_button)

        assert constructor_page.wait_for_element_invisible(Locators.ingredient_details)

    @allure.title('Проверка увеличения счетчика булок при перетаскивании')
    def test_bun_counter_increment(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.load_page(Locators.BASE_URL)
        constructor_page.go_to_constructor()
        
        drag_result = constructor_page.add_bun()

        current_counter = constructor_page.get_ingredient_counter_value(drag_result['ingredient_element'])
        expected_counter = drag_result['initial_counter'] + drag_result['expected_increment']
        
        assert current_counter == expected_counter, (
            f"Counter for bun ingredient should be {expected_counter}, but got {current_counter}. "
            f"Initial: {drag_result['initial_counter']}, Expected increment: {drag_result['expected_increment']}"
        )

    @allure.title('Проверка увеличения счетчика начинки при перетаскивании')
    def test_filling_counter_increment(self, driver):
        constructor_page = ConstructorPage(driver)
        constructor_page.load_page(Locators.BASE_URL)
        constructor_page.go_to_constructor()
        
        drag_result = constructor_page.add_filling()
        
        current_counter = constructor_page.get_ingredient_counter_value(drag_result['ingredient_element'])
        expected_counter = drag_result['initial_counter'] + drag_result['expected_increment']
        
        assert current_counter == expected_counter, (
            f"Counter for filling ingredient should be {expected_counter}, but got {current_counter}. "
            f"Initial: {drag_result['initial_counter']}, Expected increment: {drag_result['expected_increment']}"
        )

    @allure.title('Создание заказа авторизованным пользователем')
    def test_create_order_authorized_user(self, driver, register_user):
        
        profile_page = ProfilePage(driver)
        constructor_page = ConstructorPage(driver)
        
        user_data = register_user()
        profile_page.login(user_data["user"]["email"], user_data["user"]["password"])
        
        profile_page.wait_for_element_visible(Locators.order_button)
        
        constructor_page.place_new_order()
        
        assert constructor_page.is_element_visible(Locators.order_number), "Order number should be visible after placing order"
