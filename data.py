BASE_URL = "https://stellarburgers.education-services.ru"

REGISTER_URL = f"{BASE_URL}/api/auth/register"
LOGIN_URL = f"{BASE_URL}/api/auth/login"
ORDERS_URL = f"{BASE_URL}/api/orders"
USER_URL = f"{BASE_URL}/api/auth/user"
INGREDIENTS_URL = f"{BASE_URL}/api/ingredients"

VALID_INGREDIENTS = [
    "60d3b41abdacab0026a733c6",
    "609646e4dc916e00276b2870"
]

#Невалидный ингредиент
INVALID_INGREDIENT = "invalid_ingredient_id"