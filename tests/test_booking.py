from models.booking_models import CreatedBookingResponse


def test_full_booking_lifecycle(booking_client, token, booking_data):
    """
    E2E тест.
    """

    response_json = booking_client.create_booking(booking_data)

    created_booking = CreatedBookingResponse(**response_json)
    booking_id = created_booking.bookingid
    assert booking_id is not None
    assert isinstance(booking_id, int)
    fetched_data = booking_client.get_booking(booking_id)
    assert fetched_data["firstname"] == booking_data["firstname"]
    assert fetched_data["lastname"] == booking_data["lastname"]
    assert fetched_data["totalprice"] == booking_data["totalprice"]

    is_deleted = booking_client.delete_booking(booking_id, token)
    assert is_deleted is True

    raw_response = booking_client._request(method="GET", endpoint=f"/booking/{booking_id}")
    assert raw_response.status_code == 404
