import pytest
from api.user_api import UserAPI
from api.order_api import IngredientAPI
from helpers.helpers import UserHelper

@pytest.fixture(scope="function")
def registered_user():
    user_data = UserHelper.get_valid_user()
    response = UserAPI.register_user(user_data)
    if response.status_code != 200:
        pytest.fail(f"Не удалось зарегистрировать пользователя, статус: {response.status_code}")

    body = response.json()
    token = body["accessToken"]
    yield {**user_data, "accessToken": token}

    UserAPI.delete_user(token)

@pytest.fixture(scope="function")
def real_ingredients():
    """
    Получает реальные хеши ингредиентов из API один раз за сессию.
    Возвращает список из одной булки и одной начинки.
    """
    response = IngredientAPI.get_ingredients()
    if response.status_code != 200:
        pytest.fail(f"Не удалось получить ингредиенты, статус: {response.status_code}")

    all_items = response.json()["data"]
    bun = next(i for i in all_items if i["type"] == "bun")
    filling = next(i for i in all_items if i["type"] == "main")

    return [bun["_id"], filling["_id"]]
