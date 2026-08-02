import requests
from data.url import URL


class UserAPI:
    @staticmethod
    def register_user(playload: dict) -> requests.Response:
        """Регистрирует нового пользователя."""
        return requests.post(URL.REGISTER, json=playload)
    @staticmethod
    def login_user(playload: dict) -> requests.Response:
        """Авторизует пользователя."""
        return requests.post(URL.LOGIN, json=playload)
    @staticmethod
    def delete_user(token: str) -> requests.Response:
        """Удаляет пользователя."""
        headers = {"Authorization": token}
        return requests.delete(URL.USER, headers=headers)