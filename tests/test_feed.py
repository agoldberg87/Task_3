import allure
import re
import time
import pytest
from feed_page import FeedPage
from constructor_page import ConstructorPage
from profile_page import ProfilePage
from data import Locators


class TestFeedFunctionality:
    
    @allure.title('Проверка отображения деталей случайного заказа в ленте')
    def test_select_random_order(self, driver):

        constructor_page = ConstructorPage(driver)
        feed_page = FeedPage(driver)
        constructor_page.load_page(Locators.BASE_URL)
        constructor_page.go_to_feed()
        feed_page.select_random_order()

        assert feed_page.is_element_visible(Locators.feed_order_details), "Feed order details modal should be visible"

    @allure.title('Проверка отображения нового заказа в истории заказов и ленте')
    def test_new_order_appears_in_history_and_feed(self, driver, register_user):

        profile_page = ProfilePage(driver)
        constructor_page = ConstructorPage(driver)
        feed_page = FeedPage(driver)
        
        user_data = register_user()
        profile_page.login(user_data["user"]["email"], user_data["user"]["password"])
        profile_page.wait_for_element_visible(Locators.order_button)
        
        constructor_page.place_new_order()

        time.sleep(5) # Ждем, пока сгенерится номер заказа
        
        assert constructor_page.is_element_visible(Locators.order_number), "Order number should be visible after placing order"
        order_number_element = constructor_page.find_element(Locators.order_number)
        order_number = order_number_element.text
        
        order_number_match = re.search(r'\d+', order_number)
        if order_number_match:
            order_number = order_number_match.group()
        
        constructor_page.click_element(Locators.ingredient_details_close_button)
        profile_page.go_to_profile()
        profile_page.go_to_order_history()
        
        history_list_element = profile_page.find_element(Locators.history_list)
        history_text = history_list_element.text
        assert order_number in history_text, f"Order number {order_number} should be present in order history"
        
        constructor_page.go_to_feed()
        
        feed_order_items = feed_page.find_elements(Locators.feed_order_item)
        order_found_in_feed = False
        
        for order_item in feed_order_items:
            order_text = order_item.text
            if order_number in order_text:
                order_found_in_feed = True
                break
        
        assert order_found_in_feed, f"Order number {order_number} should be present in feed"

    @pytest.mark.parametrize("counter_type, locator", [
        ("total", Locators.feed_total_counter),
        ("today", Locators.feed_today_counter)
    ])
    @allure.title('Проверка увеличения счетчика выполненных заказов после создания нового заказа')
    def test_counter_increments_after_new_order(self, driver, register_user, counter_type, locator):
        
        profile_page = ProfilePage(driver)
        constructor_page = ConstructorPage(driver)
        feed_page = FeedPage(driver)
        
        profile_page.load_page(Locators.BASE_URL)
        
        try: # проверяем залогинен ли пользователь уже после первого параметра
            profile_page.wait_for_element_visible(Locators.login_button, timeout=2)
            user_data = register_user()
            profile_page.login(user_data["user"]["email"], user_data["user"]["password"])
        except:
            pass
        
        profile_page.wait_for_element_visible(Locators.order_button)
        
        constructor_page.go_to_feed()
        
        if counter_type == "total":
            initial_counter = feed_page.get_total_counter_value()
        else:  # today counter
            initial_counter = feed_page.get_today_counter_value()
        
        constructor_page.go_to_constructor()
        constructor_page.place_new_order()
        
        time.sleep(5)
        
        assert constructor_page.is_element_visible(Locators.order_number), "Order number should be visible after placing order"
        
        constructor_page.click_element(Locators.ingredient_details_close_button)
        
        constructor_page.go_to_feed()
        
        if counter_type == "total":
            new_counter = feed_page.get_total_counter_value()
        else:  # today counter
            new_counter = feed_page.get_today_counter_value()
        
        assert new_counter == initial_counter + 1, f"{counter_type} should be incremented by 1. Expected: {initial_counter + 1}, Actual: {new_counter}"
        

    @allure.title('Проверка отображения нового заказа в разделе "В работе" ленты заказов')
    def test_new_order_appears_in_feed_in_progress(self, driver, register_user):
        
        profile_page = ProfilePage(driver)
        constructor_page = ConstructorPage(driver)
        feed_page = FeedPage(driver)
        
        user_data = register_user()
        profile_page.login(user_data["user"]["email"], user_data["user"]["password"])
        profile_page.wait_for_element_visible(Locators.order_button)
        
        constructor_page.place_new_order()

        time.sleep(5) # Ждем, пока сгенерится номер заказа
        
        assert constructor_page.is_element_visible(Locators.order_number), "Order number should be visible after placing order"
        order_number_element = constructor_page.find_element(Locators.order_number)
        order_number = order_number_element.text
        
        order_number_match = re.search(r'\d+', order_number)
        if order_number_match:
            order_number = order_number_match.group()
        
        constructor_page.click_element(Locators.ingredient_details_close_button)
        constructor_page.go_to_feed()
        constructor_page.click_element(Locators.feed_in_progress) # Сейчас заказы не отобновляются без клика по секции "В работе"

        time.sleep(7) # Задержка перед отображением заказа
        
        # Проверяем, что заказ появился в разделе "В работе"
        feed_in_progress_element = feed_page.find_element(Locators.feed_in_progress)
        feed_in_progress_text = feed_in_progress_element.text
        
        assert order_number in feed_in_progress_text, f"Order number {order_number} should be present in feed in progress section"