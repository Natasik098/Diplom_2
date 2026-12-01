import pytest
import requests
import uuid

from data import REGISTER_URL, USER_URL

@pytest.fixture
def user_data():
    unique_id = uuid.uuid4().hex

    return {
        "email": f"test_{unique_id}@yandex.ru",
        "password": "TestPassword123",
        "name": "Test User"
    }

@pytest.fixture
def registered_user(user_data):
    response = requests.post(REGISTER_URL, json=user_data)

    assert response.status_code == 200
    assert response.json()["success"] is True

    access_token = response.json()["accessToken"]

    yield {
        "user_data": user_data,
        "access_token": access_token
    }

    requests.delete(
        USER_URL,
        headers={"Authorization": f"Bearer {access_token}" }
    )