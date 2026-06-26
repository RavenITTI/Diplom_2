class URL:
    BASE_URL = "https://stellarburgers.education-services.ru/api"

    # Auth
    REGISTER = f"{BASE_URL}/auth/register"
    LOGIN = f"{BASE_URL}/auth/login"
    LOGOUT = f"{BASE_URL}/auth/logout"
    USER = f"{BASE_URL}/auth/user"

    # Orders
    ORDERS = f"{BASE_URL}/orders"

    # Ingredients
    INGREDIENTS = f"{BASE_URL}/ingredients"
