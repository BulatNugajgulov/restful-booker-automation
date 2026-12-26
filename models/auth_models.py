from pydantic import BaseModel


class AuthResponse(BaseModel):
    # token может отсутствовать в ответе (например, {"reason": "Bad credentials"}),
    # обязательность токена проверяется на уровне тестов/фикстур.
    token: str | None = None
