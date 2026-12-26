import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL")

    # Секреты берутся только из переменных окружения (.env),
    # значения по умолчанию не содержат реальных учётных данных.
    USERNAME = os.getenv("USERNAME", "admin")
    PASSWORD = os.getenv("PASSWORD", "password123")

    @classmethod
    def validate(cls) -> None:
        """Fail fast: падение с понятной ошибкой, если конфигурация неполная."""
        if not cls.BASE_URL:
            raise RuntimeError(
                "Переменная окружения BASE_URL не задана. "
                "Создайте файл .env на основе .env.example и укажите BASE_URL."
            )
