def test_get_non_existent_booking(booking_client):
    """Проверяем, что API возвращает 404 для несуществующего ID."""
    response = booking_client.get_booking_response(booking_id=999999)

    assert response.status_code == 404


def test_delete_booking_without_token(booking_client, booking_data):
    """Проверяем, что нельзя удалить бронь с неверным токеном."""
    created_booking = booking_client.create_booking(booking_data)
    booking_id = created_booking["bookingid"]

    response = booking_client.delete_booking_response(booking_id=booking_id, token="wrong_token")

    assert response.status_code == 403


def test_create_booking_invalid_data(booking_client):
    """Проверяем, что API не примет невалидный JSON."""
    invalid_payload = {"firstname": "John"}

    response = booking_client.create_booking_response(payload=invalid_payload)

    assert response.status_code in [400, 500]
