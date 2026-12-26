import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL")

    # Секреты берутся только из переменных окружения (.env / GitHub Secrets),
    # значений по умолчанию нет — захардкоженные креды недопустимы.
    USERNAME = os.getenv("USERNAME")
    PASSWORD = os.getenv("PASSWORD")

    @classmethod
    def validate(cls) -> None:
        """Fail fast: падение с понятной ошибкой, если конфигурация неполная."""
        missing = [
            name
            for name, value in (
                ("BASE_URL", cls.BASE_URL),
                ("USERNAME", cls.USERNAME),
                ("PASSWORD", cls.PASSWORD),
            )
            if not value
        ]
        if missing:
            raise RuntimeError(
                f"Не заданы переменные окружения: {', '.join(missing)}. "
                "Локально создайте файл .env на основе .env.example; "
                "в CI добавьте соответствующие Secrets (Settings -> Secrets and "
                "variables -> Actions)."
            )
