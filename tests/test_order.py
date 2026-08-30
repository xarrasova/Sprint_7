import requests
import allure
import pytest
from data import BASE_URL, ORDER_ENDPOINT


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с цветом: {color}')
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_different_colors(self, color):
        payload = {
            "firstName": "Иван",
            "lastName": "Петров",
            "address": "ул. Центральная, 1",
            "metroStation": 10,
            "phone": "+7 999 999 99 99",
            "rentTime": 1,
            "deliveryDate": "2026-09-01",
            "comment": "",
            "color": color
        }
        response = requests.post(f"{BASE_URL}{ORDER_ENDPOINT}", json=payload)

        assert response.status_code == 201
        assert "track" in response.json()


@allure.feature('Список заказов')
class TestGetOrdersList:

    @allure.title('В ответе возвращается список заказов')
    def test_get_orders_list(self):
        response = requests.get(f"{BASE_URL}{ORDER_ENDPOINT}")

        assert response.status_code == 200
        assert isinstance(response.json(), dict)
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)