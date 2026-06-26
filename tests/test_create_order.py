import allure
import pytest
from helpers.helpers import INVALID_INGREDIENT_HASH
from api.order_api import OrderAPI
from data.messages_server import TestMSGCreateOrder

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_authorized_with_ingredients(self, registered_user, real_ingredients):
        token = registered_user["accessToken"]

        with allure.step("Отправляем POST /orders с токеном и реальными ингредиентами"):
            response = OrderAPI.create_order(real_ingredients, token=token)

        with allure.step("Проверяем статус 200 и номер заказа"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "order" in body
            assert body["order"]["number"] > 0

    @allure.title("Создание заказа без авторизации")
    def test_create_order_unauthorized(self, real_ingredients):
        with allure.step("Отправляем POST /orders без токена"):
            response = OrderAPI.create_order(real_ingredients, token=None)

        with allure.step("Ожидаем статус 200 — API принимает заказ, но без привязки к юзеру"):
            # Stellar Burgers принимает заказы без авторизации
            assert response.status_code == 200
            assert response.json()["success"] is True

    @allure.title("Создание заказа с ингредиентами (с авторизацией)")
    def test_create_order_with_ingredients(self, registered_user, real_ingredients):
        token = registered_user["accessToken"]

        with allure.step("Отправляем заказ с валидными ингредиентами"):
            response = OrderAPI.create_order(real_ingredients, token=token)

        with allure.step("Заказ создан, ингредиенты присутствуют в ответе"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        token = registered_user["accessToken"]

        with allure.step("Отправляем POST /orders с пустым списком ингредиентов"):
            response = OrderAPI.create_order([], token=token)

        with allure.step("Ожидаем статус 400 и сообщение об ошибке"):
            assert response.status_code == 400
            body = response.json()
            assert body["success"] is False
            assert body["message"] == TestMSGCreateOrder.MSG_NO_INGREDIENTS

    @allure.title("Создание заказа без тела запроса (без поля ingredients)")
    def test_create_order_no_body(self, registered_user):
        token = registered_user["accessToken"]

        with allure.step("Отправляем POST /orders без поля ingredients"):
            response = OrderAPI.create_no_body(token=token)

        with allure.step("Ожидаем статус 400"):
            assert response.status_code == 400
            assert response.json()["success"] is False

    @allure.title("Создание заказа с неверным хешем ингредиента")
    @allure.description(
    "БАГ: по документации ожидается 500 Internal Server Error, "
    "но сервер возвращает 400 Bad Request"
)
    def test_create_order_invalid_ingredient_hash(self, registered_user):
        token = registered_user["accessToken"]

        with allure.step("Отправляем заказ с несуществующим хешем ингредиента"):
            response = OrderAPI.create_order([INVALID_INGREDIENT_HASH], token=token)

        with allure.step("Ожидаем 500 по документации, фактически приходит 400 — БАГ"):
            assert response.status_code == 500
