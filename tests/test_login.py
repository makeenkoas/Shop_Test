"""
Тесты для страницы логина
"""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage


class TestLogin:
    """Класс с тестами логина"""
    
    def setup_method(self):
        """
        Эта функция запускается ПЕРЕД каждым тестом.
        Здесь мы создаем браузер.
        """
        # Настройки Chrome
        options = Options()
        options.add_argument("--headless=new")  # Запуск в фоне (комментируй, если хочешь видеть браузер)
        options.add_argument("--window-size=1920,1080")
        
        # Создаем драйвер
        self.driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
)
        
    def teardown_method(self):
        """
        Эта функция запускается ПОСЛЕ каждого теста.
        Закрываем браузер.
        """
        self.driver.quit()
    
    def test_successful_login(self):
        """
        Тест: успешный логин с правильными данными
        """
        # Arrange (подготовка)
        login_page = LoginPage(self.driver)
        
        # Act (действие)
        inventory_page = (login_page
                         .open()
                         .login("standard_user", "secret_sauce"))
        
        # Assert (проверка)
        assert inventory_page.is_opened(), "Страница товаров не открылась"
        assert inventory_page.get_title_text() == "Products", "Заголовок страницы не совпадает"
        assert inventory_page.get_items_count() > 0, "Нет товаров на странице"
        
    def test_failed_login_wrong_password(self):
        """
        Тест: ошибка при неверном пароле
        """
        # Arrange
        login_page = LoginPage(self.driver).open()
        
        # Act
        login_page.login("standard_user", "wrong_password")
        
        # Assert
        error_text = login_page.get_error_message()
        assert "Username and password do not match" in error_text, "Неверный текст ошибки"