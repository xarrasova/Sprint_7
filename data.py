BASE_URL = "https://qa-scooter.education-services.ru/api/v1"

COURIER_ENDPOINT = "/courier"
ORDER_ENDPOINT = "/orders"

ERROR_MISSING_FIELD = "Недостаточно данных для создания учетной записи"
ERROR_MISSING_LOGIN_FIELD = "Недостаточно данных для входа"
ERROR_LOGIN_ALREADY_USED = "Этот логин уже используется. Попробуйте другой."
ERROR_AUTH_FAILED = "Учетная запись не найдена"

ORDER_PAYLOAD = {
    "firstName": "Иван",
    "lastName": "Петров",
    "address": "ул. Центральная, 1",
    "metroStation": 10,
    "phone": "+7 999 999 99 99",
    "rentTime": 1,
    "deliveryDate": "2026-09-01",
    "comment": "",
    "color": []
}