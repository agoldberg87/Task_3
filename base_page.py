from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
import time

class BasePage():

    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.presence_of_element_located(locator)
        )
           
    def click_element(self, locator, timeout=5):
        element = WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )
        element.click()
    
    def fill_field(self, locator, text, timeout=5):
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)
    
    def wait_for_element_visible(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)
    
    def load_page(self, url):
        self.driver.get(url)
    
    def wait_for_element_invisible(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.invisibility_of_element_located(locator)
        )

    def wait_for_url_change(self, current_url, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.current_url != current_url
        )
    
    def find_elements(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.presence_of_all_elements_located(locator)
        )

    def is_element_active(self, locator):
        element = self.find_element(locator)
        active_element = self.driver.switch_to.active_element
        return element == active_element

    def handle_cookie_banner(self, banner):
        try: # если баннер еще перекрывает страницу, то клик, если уже нет, то пропускаем
            self.click_element(banner)
            self.wait_for_element_invisible(banner)
        except:
            pass
    
    def is_element_visible(self, locator):
        try:
            self.find_element(locator)
            return True
        except:
            return False
    
    def drag_and_drop(self, source_locator, target_locator, timeout=5):
        
        actions = ActionChains(self.driver)
        actions.drag_and_drop(
            self.find_element(source_locator, timeout),
            self.find_element(target_locator, timeout)
        ).perform()

    def drag_and_drop_element(self, source_element, target_locator, timeout=5):
        
        actions = ActionChains(self.driver)
        actions.drag_and_drop(
            source_element,
            self.find_element(target_locator, timeout)
        ).perform()

    def _firefox_drag_and_drop(self, source_element, target_element):
        
        # Используем JavaScript для перетаскивания в Firefox
        script = """
        var source = arguments[0];
        var target = arguments[1];
        
        // Создаем события drag and drop
        var dragStartEvent = new DragEvent('dragstart', {
            bubbles: true,
            cancelable: true,
            dataTransfer: new DataTransfer()
        });
        
        var dragOverEvent = new DragEvent('dragover', {
            bubbles: true,
            cancelable: true,
            dataTransfer: new DataTransfer()
        });
        
        var dropEvent = new DragEvent('drop', {
            bubbles: true,
            cancelable: true,
            dataTransfer: new DataTransfer()
        });
        
        // Инициируем перетаскивание
        source.dispatchEvent(dragStartEvent);
        
        // Перемещаем над целевым элементом
        target.dispatchEvent(dragOverEvent);
        
        // Бросаем элемент
        target.dispatchEvent(dropEvent);
        
        return true;
        """
        
        try:
            self.driver.execute_script(script, source_element, target_element)
        except Exception as e:
            print(f"JavaScript drag and drop failed: {e}. Using alternative method.")
            # Альтернативный метод с ActionChains
            actions = ActionChains(self.driver)
            actions.move_to_element(source_element)
            actions.click_and_hold()
            actions.move_to_element(target_element)
            actions.release()
            actions.perform()
        
        time.sleep(1)

    def click_element_with_scroll(self, element):

        self.scroll_to_element(element)
        element.click()

