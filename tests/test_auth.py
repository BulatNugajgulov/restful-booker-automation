import pytest

from models.auth_models import AuthResponse


@pytest.mark.smoke
def test_get_token(auth_client):
    """Получение токена: статус 200 и валидная схема ответа."""
    response = auth_client.get_token_response()
    assert response.status_code == 200, "Сервер вернул ошибку при авторизации"

    parsed = AuthResponse.model_validate(response.json())
    assert isinstance(parsed.token, str)
    assert len(parsed.token) > 10


@pytest.mark.xfail(
    reason="RESTful Booker выдаёт токен даже для произвольных учётных данных",
    strict=True,
)
def test_get_token_invalid_credentials(auth_client):
    """Неверные учётные данные не должны выдавать токен."""
    response = auth_client.get_token_response(username="wrong_user", password="wrong_pass")
    assert response.status_code == 403
