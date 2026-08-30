import pytest
import requests
from data import BASE_URL, COURIER_ENDPOINT
from new_user import register_new_courier_and_return_login_password


@pytest.fixture
def courier():
    login, password, first_name = register_new_courier_and_return_login_password()
    yield login, password, first_name

    try:
        login_response = requests.post(
            f"{BASE_URL}{COURIER_ENDPOINT}/login",
            json={"login": login, "password": password}
        )
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            requests.delete(f"{BASE_URL}{COURIER_ENDPOINT}/{courier_id}")
    except Exception:
        pass