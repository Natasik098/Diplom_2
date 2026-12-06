import pytest
import uuid

from data import REGISTER_URL, USER_URL
from helpers import create_user, delete_user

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
    response = create_user(user_data, REGISTER_URL)
    access_token = response.json().get("accessToken")

    yield {
        "user_data": user_data,
        "access_token": access_token,
        "response": response
    }

    if access_token:
        delete_user(USER_URL, access_token)