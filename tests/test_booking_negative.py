def test_get_non_existent_booking(booking_client):
    """Проверяем, что API возвращает 404 для несуществующего ID."""
    response = booking_client._request(method="GET", endpoint="/booking/999999")

    assert response.status_code == 404


def test_delete_booking_without_token(booking_client, booking_data):
    """Проверяем, что нельзя удалить бронь с неверным токеном."""
    created_booking = booking_client.create_booking(booking_data)
    booking_id = created_booking["bookingid"]

    response = booking_client._request(
        method="DELETE",
        endpoint=f"/booking/{booking_id}",
        headers={"Cookie": "token=wrong_token"}
    )

    assert response.status_code == 403


def test_create_booking_invalid_data(booking_client):
    """Проверяем, что API не примет невалидный JSON."""
    invalid_payload = {"firstname": "John"}

    response = booking_client._request(
        method="POST",
        endpoint="/booking",
        json=invalid_payload
    )

    assert response.status_code in [400, 500]
