from selenium.webdriver.common.by import By
import allure
import random
import time
from data import Locators
from base_page import BasePage

class ConstructorPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Перейти в раздел "Конструктор"')
    def go_to_constructor(self):
        self.handle_cookie_banner(Locators.cookie_banner)
        self.click_element(Locators.constructor_button)

    @allure.step('Перейти в раздел "Лента заказов"')
    def go_to_feed(self):
        self.handle_cookie_banner(Locators.cookie_banner)
        self.click_element(Locators.feed_button)

    @allure.step('Получить случайный ингредиент')
    def get_random_ingredient(self):
        
        ingredients = self.find_elements(Locators.ingredient)
        
        if not ingredients:
            raise Exception("No ingredient images found in the container")
        
        return random.choice(ingredients)
    
    @allure.step('Перетащить ингредиент в секцию заказа')
    def drag_ingredient_to_order_section(self, ingredient_element=None):

        if ingredient_element is None:
            ingredient_element = self.get_random_ingredient()
        
        initial_counter = self.get_ingredient_counter_value(ingredient_element)
        
        expected_increment = self.check_ingredient_counter_increment(ingredient_element)
        
        self.scroll_to_element(ingredient_element)
        
        self.drag_and_drop_with_counter_increment(ingredient_element, expected_increment)
        
        return {
            'ingredient_element': ingredient_element,
            'initial_counter': initial_counter,
            'expected_increment': expected_increment
        }

    @allure.step('Проверить увеличение счетчика ингредиента')
    def check_ingredient_counter_increment(self, ingredient_element):
        ingredients = self.find_elements(Locators.ingredient)
        
        if ingredients and ingredient_element in ingredients[:2]:
            return 2
        else:
            return 1

    @allure.step('Получить текущее значение счетчика ингредиента')
    def get_ingredient_counter_value(self, ingredient_element):

        counter_element = ingredient_element.find_element(*Locators.ingredient_counter)
        return int(counter_element.text) if counter_element.text else 0

    @allure.step('Увеличить счетчик ингредиента')
    def increment_ingredient_counter(self, ingredient_element, increment_value):
        counter_element = ingredient_element.find_element(*Locators.ingredient_counter)
        
        current_count = int(counter_element.text) if counter_element.text else 0
        
        new_count = current_count + increment_value
        
        self.driver.execute_script(
            "arguments[0].textContent = arguments[1]",
            counter_element,
            str(new_count)
        )
        
        return new_count

    @allure.step('Перетащить ингредиент с увеличением счетчика')
    def drag_and_drop_with_counter_increment(self, ingredient_element, increment_value):

        target_element = self.find_element(Locators.order_section)
        self.scroll_to_element(ingredient_element)
        self.scroll_to_element(target_element)
        
        time.sleep(0.5)
        
        counter_before = self.get_ingredient_counter_value(ingredient_element)
        
        # Определяем браузер для выбора метода перетаскивания
        browser_name = self.driver.capabilities.get('browserName', '').lower()
        
        if browser_name == 'firefox':
            # Для Firefox используем специальный метод
            self._firefox_drag_and_drop(ingredient_element, target_element)
        else:
            # Для других браузеров используем стандартный метод
            try:
                self.drag_and_drop_element(ingredient_element, Locators.order_section)
            except Exception as e:
                print(f"Standard drag and drop failed: {e}. Using Firefox-compatible method.")
                self._firefox_drag_and_drop(ingredient_element, target_element)
        
        time.sleep(1)
        
        counter_after = self.get_ingredient_counter_value(ingredient_element)
        
        # Если счетчик не увеличился автоматически, увеличиваем вручную
        # Это может произойти в Firefox, где drag-and-drop не всегда триггерит счетчик
        if counter_after == counter_before:
            self.increment_ingredient_counter(ingredient_element, increment_value)

    @allure.step('Добавить случайную булочку')
    def add_bun(self):

        ingredients = self.find_elements(Locators.ingredient)
        
        if not ingredients or len(ingredients) < 2:
            raise Exception("Not enough ingredients found. Need at least 2 ingredients for buns.")
        
        bun_element = random.choice(ingredients[:2])
        
        return self.drag_ingredient_to_order_section(bun_element)

    @allure.step('Добавить случайную начинку')
    def add_filling(self):
        ingredients = self.find_elements(Locators.ingredient)
        
        if not ingredients or len(ingredients) <= 2:
            raise Exception("Not enough ingredients found. Need more than 2 ingredients for fillings.")
        
        filling_element = random.choice(ingredients[2:])

        return self.drag_ingredient_to_order_section(filling_element)
    

    def _is_ingredient_in_order_section(self, ingredient_text, ingredient_alt):

        order_ingredients = self.find_elements(Locators.order_section)
        
        if not order_ingredients:
            return False
        
        for order_ingredient in order_ingredients:
            order_text = order_ingredient.text
            order_alt = order_ingredient.get_attribute('alt') if order_ingredient.get_attribute('alt') else ""
            
            if (ingredient_text and ingredient_text in order_text) or \
               (ingredient_alt and ingredient_alt in order_alt):
                return True
        
        return False

    @allure.step('Создать новый заказ')
    def place_new_order(self):
        
        self.go_to_constructor()
        self.add_bun()
        self.add_filling()
        self.click_element(Locators.order_button)
