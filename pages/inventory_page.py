"""
Page Object для страницы товаров (после логина)
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class InventoryPage:
    # Локаторы
    TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    
    def __init__(self, driver: WebDriver):
        self.driver = driver
        
    def is_opened(self) -> bool:
        """Проверить, что мы на странице товаров"""
        return "inventory.html" in self.driver.current_url
    
    def get_title_text(self) -> str:
        """Получить текст заголовка страницы"""
        return self.driver.find_element(*self.TITLE).text
    
    def get_items_count(self) -> int:
        """Получить количество товаров на странице"""
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))
    
    def add_first_item_to_cart(self):
        """Добавить первый товар в корзину"""
        self.driver.find_element(*self.ADD_TO_CART_BUTTON).click()
        return self
        
    def get_cart_count(self) -> int:
        """
        Получить количество товаров в корзине
        Если бейджа нет - возвращаем 0
        """
        badges = self.driver.find_elements(*self.CART_BADGE)
        if badges:
            return int(badges[0].text)
        return 0