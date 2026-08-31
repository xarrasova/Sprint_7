import random
import string
import requests
from data import BASE_URL, COURIER_ENDPOINT


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def delete_courier_by_login_password(login, password):
    response = requests.post(
        f"{BASE_URL}{COURIER_ENDPOINT}/login",
        json={"login": login, "password": password}
    )
    if response.status_code == 200:
        courier_id = response.json().get("id")
        requests.delete(f"{BASE_URL}{COURIER_ENDPOINT}/{courier_id}")