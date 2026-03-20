"""
Page Object для страницы логина https://www.saucedemo.com/
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    # Локаторы (как найти элементы на странице)
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    
    def __init__(self, driver: WebDriver):
        """
        Конструктор класса. Принимает драйвер браузера.
        """
        self.driver = driver
        
    def open(self):
        """Открыть страницу логина"""
        self.driver.get("https://www.saucedemo.com/")
        return self
        
    def enter_username(self, username: str):
        """Ввести имя пользователя"""
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        return self
        
    def enter_password(self, password: str):
        """Ввести пароль"""
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        return self
        
    def click_login(self):
        """Нажать кнопку логина"""
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        # После клика мы попадаем на страницу товаров
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)
    
    def get_error_message(self) -> str:
        """Получить текст ошибки (если есть)"""
        return self.driver.find_element(*self.ERROR_MESSAGE).text
    
    def login(self, username: str, password: str):
        """
        Комбо-метод: выполняет полный логин за один вызов
        """
        self.enter_username(username)
        self.enter_password(password)
        return self.click_login()