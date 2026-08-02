import allure
import pytest
from api.user_api import UserAPI
from data.messages_server import TestMSGCreateOrder

@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, registered_user):
        payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
        }

        with allure.step("Отправляем POST /auth/login с корректными данными"):
            response = UserAPI.login_user(payload)

        with allure.step("Проверяем статус 200 и наличие токена"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "accessToken" in body
            assert "refreshToken" in body

    @allure.title("Вход с неверным email и паролем")
    def test_login_wrong_credentials(self):
        payload = {
            "email": "wrong_user@nowhere.com",
            "password": "WrongPass999",
        }

        with allure.step("Отправляем POST /auth/login с несуществующими данными"):
            response = UserAPI.login_user(payload)

        with allure.step("Ожидаем статус 401 и сообщение об ошибке"):
            assert response.status_code == 401
            body = response.json()
            assert body["success"] is False
            assert body["message"] == TestMSGCreateOrder.MSG_WRONG_CREDENTIALS

    @allure.title("Вход с верным email, но неверным паролем")
    def test_login_wrong_password_only(self, registered_user):
        payload = {
            "email": registered_user["email"],
            "password": "DefinitelyWrongPass!",
        }

        with allure.step("Отправляем POST /auth/login с неверным паролем"):
            response = UserAPI.login_user(payload)

        with allure.step("Ожидаем статус 401"):
            assert response.status_code == 401
            assert response.json()["success"] is False
