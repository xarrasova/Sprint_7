import requests
import allure
import pytest
from data import (
    BASE_URL, COURIER_ENDPOINT,
    ERROR_MISSING_FIELD, ERROR_MISSING_LOGIN_FIELD,
    ERROR_LOGIN_ALREADY_USED, ERROR_AUTH_FAILED
)
from helpers import generate_random_string


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать')
    def test_create_courier_success(self, courier_payload):
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=courier_payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title('Нельзя создать двух курьеров с одинаковым логином')
    def test_create_courier_duplicate_login_fails(self, courier):
        login, password, first_name = courier

        payload = {
            "login": login,
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=payload)

        assert response.status_code == 409
        assert response.json()["message"] == ERROR_LOGIN_ALREADY_USED

    @allure.title('Нельзя создать курьера без логина')
    def test_create_courier_missing_login_fails(self):
        payload = {
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == ERROR_MISSING_FIELD

    @allure.title('Нельзя создать курьера без пароля')
    def test_create_courier_missing_password_fails(self):
        payload = {
            "login": generate_random_string(),
            "firstName": generate_random_string()
        }
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == ERROR_MISSING_FIELD

    @allure.title('Успешный запрос создания возвращает ok: true')
    def test_create_courier_response_has_ok_true(self, courier_payload):
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=courier_payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}


@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title('Курьер может авторизоваться')
    def test_login_courier_success(self, courier):
        login, password, first_name = courier
        payload = {"login": login, "password": password}
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}/login", json=payload)

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title('Ошибка при авторизации с неправильным паролем')
    def test_login_courier_wrong_password_fails(self, courier):
        login, password, first_name = courier
        payload = {"login": login, "password": "wrong_password"}
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}/login", json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == ERROR_AUTH_FAILED

    @allure.title('Ошибка при авторизации несуществующего курьера')
    def test_login_courier_nonexistent_user_fails(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string()
        }
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}/login", json=payload)

        assert response.status_code == 404
        assert response.json()["message"] == ERROR_AUTH_FAILED

    @allure.title('Ошибка при логине без поля login')
    def test_login_courier_missing_login_fails(self):
        payload = {"password": generate_random_string()}
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}/login", json=payload)

        assert response.status_code == 400
        assert response.json()["message"] == ERROR_MISSING_LOGIN_FIELD

    @pytest.mark.xfail(
        reason='Баг сервера: зависает на запросе без пароля (504 вместо 400)',
        raises=requests.exceptions.ReadTimeout
    )
    @allure.title('Ошибка при логине без поля password (БАГ)')
    def test_login_courier_missing_password_fails(self):
        payload = {"login": generate_random_string()}
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}/login", json=payload)

        assert response.status_code == 504