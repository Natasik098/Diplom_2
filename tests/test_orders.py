import requests
import allure

from data import ORDERS_URL, INGREDIENTS_URL

class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_with_authorization(self, registered_user):
        headers = {
            "Authorization": registered_user["access_token"]
        }

        with allure.step("Получить список ингредиентов"):
            ingredients_response = requests.get(INGREDIENTS_URL)
            assert ingredients_response.status_code == 200

            ingredients = ingredients_response.json()["data"]
            ingredient_ids = [
                ingredients[0]["_id"],
                ingredients[1]["_id"]
            ]

        with allure.step("Создать заказ с авторизацией"):
            response = requests.post(
                ORDERS_URL,
                json={"ingredients": ingredient_ids},
                headers=headers
            )

        with allure.step("Проверить успешное создание заказа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert "order" in response.json()

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self):
        ingredients_response = requests.get(INGREDIENTS_URL)
        ingredients = ingredients_response.json()["data"]

        ingredient_ids = [
            ingredients[0]["_id"],
            ingredients[1]["_id"]
        ]

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": ingredient_ids}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self):
        ingredients_response = requests.get(INGREDIENTS_URL)
        assert ingredients_response.status_code == 200

        ingredients = ingredients_response.json()["data"]
        ingredient_ids = [
            ingredients[0]["_id"],
            ingredients[1]["_id"]
        ]

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": ingredient_ids}
        )

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "order" in response.json()

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        headers = {
            "Authorization": registered_user["access_token"]
        }

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": []},
            headers=headers
        )

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient(self, registered_user):
        headers = {
            "Authorization": registered_user["access_token"]
        }

        response = requests.post(
            ORDERS_URL,
            json={"ingredients": ["invalid_ingredient_id"]},
            headers=headers
        )

        assert response.status_code == 500









