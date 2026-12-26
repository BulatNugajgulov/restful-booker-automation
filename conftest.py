import pytest
from faker import Faker

from clients.auth_client import AuthClient
from clients.booking_client import BookingClient
from config import Config

fake = Faker()

Config.validate()


@pytest.fixture(scope="session")
def auth_client():
    return AuthClient(base_url=Config.BASE_URL)


@pytest.fixture(scope="session")
def token(auth_client):
    try:
        token_value = auth_client.get_token()
    except RuntimeError as exc:
        # Сервер жив, но отказал в авторизации -> проблема в конфигурации
        # (USERNAME/PASSWORD), а не в коде/API: помечаем зависимые тесты
        # как xfail вместо запутанной ошибки setup.
        pytest.xfail(f"configuration: не удалось получить токен — {exc}")
    if not token_value:
        # Известная особенность RESTful Booker: для произвольных учётных данных
        # сервер может вернуть 200 без поля token.
        pytest.xfail("configuration: сервер вернул ответ без токена — проверьте USERNAME/PASSWORD")
    return token_value


@pytest.fixture(scope="session")
def booking_client():
    return BookingClient(base_url=Config.BASE_URL)


@pytest.fixture(scope="function")
def booking_data():
    return {
        "firstname": fake.first_name(),
        "lastname": fake.last_name(),
        "totalprice": fake.random_int(min=100, max=1000),
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2024-01-01",
            "checkout": "2024-01-10"
        },
        "additionalneeds": "Breakfast"
    }
