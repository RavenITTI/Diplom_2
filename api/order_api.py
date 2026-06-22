import requests
from data.url import URL



class OrderAPI:
    @staticmethod
    def create_order(ingredients: dict, token: str) -> requests.Response:
        """Создает новый заказ."""
        headers = {"Authorization": token}
        return requests.post(URL.ORDERS, json={"ingredients": ingredients}, headers=headers)
    @staticmethod
    def create_no_body(token: str) -> requests.Response:
        """Создает заказ без тела запроса."""
        headers = {"Authorization": token}
        return requests.post(URL.ORDERS, headers=headers)
    
class IngredientAPI:
    @staticmethod
    def get_ingredients() -> requests.Response:
        """Получает список ингредиентов."""
        return requests.get(URL.INGREDIENTS)