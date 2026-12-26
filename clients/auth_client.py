from clients.base_client import BaseClient
from config import Config
from models.auth_models import AuthResponse


class AuthClient(BaseClient):
    def get_token_response(self, username: str | None = None, password: str | None = None):
        """Возвращает сырой ответ — ассерты остаются на стороне тестов."""
        payload = {
            "username": username or Config.USERNAME,
            "password": password or Config.PASSWORD,
        }
        return self._request(method="POST", endpoint="/auth", json=payload)

    def get_token(self, username: str | None = None, password: str | None = None) -> str:
        response = self.get_token_response(username, password)
        if response.status_code != 200:
            raise RuntimeError(
                f"Авторизация завершилась со статусом {response.status_code}: {response.text}"
            )
        return AuthResponse.model_validate(response.json()).token
