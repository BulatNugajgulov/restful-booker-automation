import responses

from config import Config


@responses.activate
def test_api_returns_500_error(booking_client):
    fake_url = f"{Config.BASE_URL}/booking/1"
    responses.add(
        responses.GET,
        fake_url,
        json={"error": "Internal Server Error"},
        status=500
    )
    response = booking_client._request(method="GET", endpoint="/booking/1")
    assert response.status_code == 500
    assert response.json()["error"] == "Internal Server Error"