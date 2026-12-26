import responses

from clients.booking_client import BookingClient
from models.booking_models import CreatedBookingResponse


@responses.activate
def test_api_returns_500_error():
    """Мок серверной ошибки 500 без обращения к реальному API.

    Клиент создаётся с фиксированным base_url и не зависит от Config.BASE_URL,
    чтобы тест был стабильным и не ломался при изменении конфигурации.
    """
    mock_base_url = "https://mock.example.com"
    client = BookingClient(base_url=mock_base_url)

    responses.add(
        responses.GET,
        f"{mock_base_url}/booking/1",
        json={"error": "Internal Server Error"},
        status=500,
    )

    response = client.get_booking_response(booking_id=1)

    assert response.status_code == 500
    assert response.json()["error"] == "Internal Server Error"


@responses.activate
def test_create_booking_success_mocked():
    """Мок успешного создания брони — проверка схемы ответа через Pydantic."""
    mock_base_url = "https://mock.example.com"
    client = BookingClient(base_url=mock_base_url)

    mocked_payload = {
        "bookingid": 42,
        "booking": {
            "firstname": "John",
            "lastname": "Doe",
            "totalprice": 111,
            "depositpaid": True,
            "bookingdates": {"checkin": "2024-01-01", "checkout": "2024-01-10"},
            "additionalneeds": "Breakfast",
        },
    }
    responses.add(responses.POST, f"{mock_base_url}/booking", json=mocked_payload, status=200)

    result = client.create_booking(payload={"firstname": "John"})

    parsed = CreatedBookingResponse(**result)
    assert parsed.bookingid == 42
    assert parsed.booking.firstname == "John"
