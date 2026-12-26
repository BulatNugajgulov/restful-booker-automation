from clients.base_client import BaseClient


class BookingClient(BaseClient):
    """Тонкие методы-обёртки над HTTP. Проверки статусов — в тестах."""

    def create_booking_response(self, payload: dict):
        return self._request(method="POST", endpoint="/booking", json=payload)

    def create_booking(self, payload: dict) -> dict:
        response = self.create_booking_response(payload)
        response.raise_for_status()
        return response.json()

    def get_booking_response(self, booking_id: int | str):
        return self._request(method="GET", endpoint=f"/booking/{booking_id}")

    def get_booking(self, booking_id: int | str) -> dict:
        response = self.get_booking_response(booking_id)
        response.raise_for_status()
        return response.json()

    def delete_booking_response(self, booking_id: int | str, token: str):
        return self._request(
            method="DELETE",
            endpoint=f"/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
        )

    def delete_booking(self, booking_id: int | str, token: str) -> bool:
        response = self.delete_booking_response(booking_id, token)
        response.raise_for_status()
        return True
