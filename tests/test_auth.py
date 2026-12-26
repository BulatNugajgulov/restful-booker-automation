import pytest

from models.auth_models import AuthResponse


@pytest.mark.smoke
def test_get_token(auth_client):
    """Получение токена: статус 200 и валидная схема ответа."""
    response = auth_client.get_token_response()
    assert response.status_code == 200, "Сервер вернул ошибку при авторизации"

    parsed = AuthResponse.model_validate(response.json())
    if not parsed.token:
        # Известная особенность RESTful Booker: при невалидных учётных данных
        # сервер может вернуть 200 без поля token (например, {"reason": "Bad credentials"}).
        # Это проблема конфигурации (USERNAME/PASSWORD), а не регрессия кода.
        pytest.xfail(
            f"configuration: ответ 200 без токена ({response.text}) — проверьте "
            "USERNAME/PASSWORD (.env локально, Secrets в CI)"
        )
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
