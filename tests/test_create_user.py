import allure
import pytest
from helpers.helpers import UserHelper
from api.user_api import UserAPI
from data.messages_server import TestMSGCreateOrder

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
            assert body["message"] == TestMSGCreateOrder.MSG_USER_ALREADY_EXISTS

    @pytest.mark.parametrize("payload", [
    {"password": "Test1234!", "name": "NoEmail"},
    {"email": "nopwd@test.com", "name": "NoPwd"},
    {"email": "noname@test.com", "password": "Test1234!"},
      ])
    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_missing_required_field(self, payload):
        with allure.step("Отправляем запрос с неполными данными"):
            response = UserAPI.register_user(payload)

        
        with allure.step("Ожидаем статус 403 и ошибку в ответе"):
            assert response.status_code == 403
            assert response.json()["success"] is False
            assert response.json()["message"] == TestMSGCreateOrder.MSG_REQUIRED_FIELDS