"""
Тесты для открытого API (jsonplaceholder.typicode.com)
Это учебный API, который всегда доступен
"""
import requests
import pytest

class TestAPI:
    """Тесты для проверки API"""
    
    def test_get_users(self):
        """Проверяем получение списка пользователей"""
        response = requests.get("https://jsonplaceholder.typicode.com/users")
        
        assert response.status_code == 200
        assert len(response.json()) > 0
        assert "name" in response.json()[0]
    
    def test_create_user(self):
        """Проверяем создание нового пользователя"""
        new_user = {
            "name": "Константин Горбунов",
            "username": "kostya_test",
            "email": "test@example.com"
        }
        
        response = requests.post(
            "https://jsonplaceholder.typicode.com/users",
            json=new_user
        )
        
        assert response.status_code == 201  # Created
        assert response.json()["name"] == new_user["name"]
        assert "id" in response.json()