import pytest

BASE_PAYLOAD = {
    "firstname": "John",
    "lastname": "Doe",
    "totalprice": 100,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2024-01-01",
        "checkout": "2024-01-10"
    },
    "additionalneeds": "Breakfast"
}


@pytest.mark.parametrize("payload_modifier, expected_status", [
    ({"totalprice": -100}, [400, 500]),

    ({"firstname": ""}, [400, 500]),

    ({"bookingdates": {"checkin": "2024-01-10", "checkout": "2024-01-01"}}, [400, 500]),
], ids=["negative_price", "empty_firstname", "invalid_dates"])
@pytest.mark.xfail(strict=True, reason="API пропускает невалидные данные")
def test_create_booking_boundary(booking_client, payload_modifier, expected_status):
    """
    Проверяем граничные значения: сервер должен отклонять некорректные данные.
    """
    payload = BASE_PAYLOAD.copy()
    payload.update(payload_modifier)

    response = booking_client._request(method="POST", endpoint="/booking", json=payload)

    assert response.status_code in expected_status
