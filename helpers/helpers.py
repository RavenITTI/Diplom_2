import allure
import random
import string



class UserHelper:
    @staticmethod
    def generate_random_string(length=8):
     """Генерирует случайную строку из букв нижнего регистра."""
     return ''.join(random.choices(string.ascii_lowercase, k=length))
    
    @staticmethod
    def get_valid_user():
        """Возвращает данные нового уникального пользователя."""
        randomer = UserHelper.generate_random_string()
        return {
         "email": f"test_{randomer}@test.com",
         "password": "Test1234!",
         "name": f"User_{randomer}",
        }

        
VALID_INGREDIENTS = [
    "61c0c5a71d1f82001bdaaa6d", 
    "61c0c5a71d1f82001bdaaa6f",  
]
INVALID_INGREDIENT_HASH = "000000000000000000000000"