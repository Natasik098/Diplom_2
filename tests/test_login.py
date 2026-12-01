import requests
import allure

from data import LOGIN_URL

class TestLogin:

    @allure.title("Успешная авторизация зарегистрированного пользователя")
    def test_login_success(self, registered_user):
        user_data = registered_user["user_data"]

        with allure.step("Отправить запрос на авторизацию"):
            response = requests.post(
                LOGIN_URL,
                json={
                    "email": user_data["email"],
                    "password": user_data["password"]
                }
            )

        with allure.step("Проверить успешную авторизацию"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == user_data["email"]
            assert "accessToken" in response.json()
            assert "refreshToken" in response.json()

    @allure.title("Авторизация с неправильным паролем")
    def test_login_with_incorrect_password(self, registered_user):
        user_data = registered_user["user_data"]

        response = requests.post(
            LOGIN_URL,
            json={
                "email": user_data["email"],
                "password": "WrongPassword123"
            }
        )

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == (
            "email or password are incorrect"
        )