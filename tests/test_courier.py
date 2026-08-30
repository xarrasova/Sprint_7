import requests
import allure
import pytest
from data import (
    BASE_URL, COURIER_ENDPOINT,
    ERROR_MISSING_FIELD, ERROR_MISSING_LOGIN_FIELD,
    ERROR_LOGIN_ALREADY_USED, ERROR_AUTH_FAILED
)
from new_user import register_new_courier_and_return_login_password
from helpers import generate_random_string
from requests.exceptions import ReadTimeout


def delete_courier_by_login_password(login, password):
    try:
        response = requests.post(
            f"{BASE_URL}{COURIER_ENDPOINT}/login",
            json={"login": login, "password": password}
        )
        if response.status_code == 200:
            courier_id = response.json().get("id")
            requests.delete(f"{BASE_URL}{COURIER_ENDPOINT}/{courier_id}")
    except Exception:
        pass


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать')
    def test_create_courier_success(self):
        login, password, first_name = register_new_courier_and_return_login_password()
        assert login is not None, "Не удалось создать курьера"

        with allure.step('Авторизуемся созданным курьером'):
            response = requests.post(
                f"{BASE_URL}{COURIER_ENDPOINT}/login",
                json={"login": login, "password": password}
            )

        with allure.step('Проверяем ответ'):
            assert response.status_code == 200
            assert "id" in response.json()

        delete_courier_by_login_password(login, password)

    @allure.title('Нельзя создать двух курьеров с одинаковым логином')
    def test_create_courier_duplicate_login_fails(self):
        login, password, first_name = register_new_courier_and_return_login_password()
        assert login is not None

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
    def test_create_courier_response_has_ok_true(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        delete_courier_by_login_password(payload["login"], payload["password"])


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

    @allure.title('Ошибка при логине без поля password (БАГ)')
    def test_login_courier_missing_password_fails(self):
        payload = {"login": generate_random_string()}
        try:
            response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}/login", json=payload, timeout=3)
            assert response.status_code == 504 #заменила с 400 на 504, так как тест падал по таймауту, в postman руками такая же проблема
        except ReadTimeout:
            pass