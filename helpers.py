import requests

def create_user(user_data, register_url):
    return requests.post(register_url, json=user_data)

def delete_user(user_url, access_token):
    return requests.delete(
        user_url,
        headers={"Authorization": access_token}
    )