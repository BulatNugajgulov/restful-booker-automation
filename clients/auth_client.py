from clients.base_client import BaseClient


class AuthClient(BaseClient):
    def get_token(self, username="admin", password="password123"):
        payload = {
            "username": username,
            "password": password
        }

        response = self._request(method="POST", endpoint="/auth", json=payload)

        assert response.status_code == 200, "Сервер вернул ошибку при авторизации"

        return response.json()["token"]
