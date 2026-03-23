from selenium.webdriver.common.by import By
import allure
import random
import re
from data import Locators
from base_page import BasePage

class FeedPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Выбрать случайный заказ из ленты и открыть его детали')
    def select_random_order(self):

        order_items = self.find_elements(Locators.feed_order_item)
        
        if not order_items:
            raise Exception("No order items found in the feed")
        
        return self.click_element_with_scroll(random.choice(order_items))
        

    def _extract_order_number(self, order_text):

        numbers = re.findall(r'\d+', order_text)
        if numbers:
            return numbers[0]  # Возвращаем первое найденное число как номер заказа
        
        return None

    @allure.step('Получить количество заказов в ленте')
    def get_order_count(self):

        order_items = self.find_elements(Locators.feed_order_item)
        return len(order_items)

    @allure.step('Получить значение счетчика выполненных заказов за все время')
    def get_total_counter_value(self):
        
        total_counter_element = self.find_element(Locators.feed_total_counter)
        return int(total_counter_element.text)

    @allure.step('Получить значение счетчика выполненных заказов за сегодня')
    def get_today_counter_value(self):
        
        today_counter_element = self.find_element(Locators.feed_today_counter)
        return int(today_counter_element.text)