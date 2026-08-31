import pytest
from data import BASE_URL, COURIER_ENDPOINT
from new_user import register_new_courier_and_return_login_password
from helpers import generate_random_string, delete_courier_by_login_password


@pytest.fixture
def courier():
    login, password, first_name = register_new_courier_and_return_login_password()
    yield login, password, first_name
    delete_courier_by_login_password(login, password)


@pytest.fixture
def courier_payload():
    login = generate_random_string()
    password = generate_random_string()
    first_name = generate_random_string()
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    yield payload
    delete_courier_by_login_password(login, password)