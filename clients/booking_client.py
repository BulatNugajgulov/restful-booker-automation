from clients.base_client import BaseClient


class BookingClient(BaseClient):
    def create_booking(self, payload):
        response = self._request(method="POST", endpoint="/booking", json=payload)
        assert response.status_code == 200
        return response.json()

    def get_booking(self, booking_id):
        response = self._request(method="GET", endpoint=f"/booking/{booking_id}")
        assert response.status_code == 200
        return response.json()

    def delete_booking(self, booking_id, token):
        response = self._request(
            method="DELETE",
            endpoint=f"/booking/{booking_id}",
            headers={"Cookie": f"token={token}"}
        )
        assert response.status_code == 201
        return True
