import allure
import pytest
from helpers.helpers import UserHelper
from api.user_api import UserAPI


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        user_data = UserHelper.get_valid_user()

        with allure.step("Отправляем POST /auth/register с уникальными данными"):
            response = UserAPI.register_user(user_data)

        with allure.step("Проверяем статус 200 и success: true"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "accessToken" in body

      
        UserAPI.delete_user(body["accessToken"])

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_duplicate_user(self, registered_user):
        duplicate_payload = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"],
        }

        with allure.step("Отправляем повторную регистрацию с теми же данными"):
            response = UserAPI.register_user(duplicate_payload)

        with allure.step("Ожидаем статус 403 и сообщение об ошибке"):
            assert response.status_code == 403
            body = response.json()
            assert body["success"] is False
            assert body["message"] == "User already exists"

    @allure.title("Создание пользователя без поля email")
    def test_create_user_missing_email(self):
        payload = {"password": "Test1234!", "name": "NoEmail"}

        with allure.step("Отправляем запрос без поля email"):
            response = UserAPI.register_user(payload)

        with allure.step("Ожидаем статус 403 и указание на обязательные поля"):
            assert response.status_code == 403
            body = response.json()
            assert body["success"] is False
            assert body["message"] == "Email, password and name are required fields"

    @allure.title("Создание пользователя без поля password")
    def test_create_user_missing_password(self):
        payload = {"email": "nopwd@test.com", "name": "NoPwd"}

        with allure.step("Отправляем запрос без поля password"):
            response = UserAPI.register_user(payload)

        with allure.step("Ожидаем статус 403"):
            assert response.status_code == 403
            assert response.json()["success"] is False

    @allure.title("Создание пользователя без поля name")
    def test_create_user_missing_name(self):
        payload = {"email": "noname@test.com", "password": "Test1234!"}

        with allure.step("Отправляем запрос без поля name"):
            response = UserAPI.register_user(payload)

        with allure.step("Ожидаем статус 403"):
            assert response.status_code == 403
            assert response.json()["success"] is False
