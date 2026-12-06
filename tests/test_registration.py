import requests
import allure

from data import REGISTER_URL

class TestRegistration:

    @allure.title("Успешная регистрация нового пользователя")
    def test_create_user_success(self, registered_user):
        response = registered_user["response"]
        user_data = registered_user["user_data"]

        with allure.step("Проверить успешную регистрацию"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == user_data["email"]
            assert response.json()["user"]["name"] == user_data["name"]

    @allure.title("Регистрация уже существующего пользователя")
    def test_create_existing_user(self, registered_user):
        response = requests.post(
            REGISTER_URL,
            json=registered_user["user_data"]
        )

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "User already exists"

    @allure.title("Регистрация без обязательного поля")
    def test_create_user_without_required_field(self, user_data):
        user_data.pop("name")

        response = requests.post(REGISTER_URL, json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == (
            "Email, password and name are required fields"
        )