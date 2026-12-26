# RESTful Booker API Automation Framework 🚀

A professional API testing framework built from scratch, demonstrating modern test automation best practices.

## 🛠 Tech Stack
- **Language:** Python 3.9+
- **Test Runner:** Pytest
- **HTTP Client:** Requests (wrapped in a custom OOP `BaseClient`)
- **Validation:** Pydantic (strict schema validation)
- **Test Data:** Faker (dynamic data generation)
- **Reporting:** Allure Report
- **CI/CD:** GitHub Actions
- **Linting:** Ruff

## ✨ Key Features
- **OOP Architecture:** Clients (`AuthClient`, `BookingClient`) inherit from a `BaseClient` that handles sessions, timeouts, and automatic Allure logging.
- **Strict Validation:** Responses are validated using Pydantic models to ensure data integrity (not just status codes).
- **Fixtures:** Reusable session-scoped tokens and function-scoped dynamic test data.
- **Mocks:** Simulating server errors (e.g., HTTP 500) using the `responses` library without hitting the real API.
- **Parallel Execution:** Tests run simultaneously using `pytest-xdist`.
- **Data-Driven Tests:** Boundary and negative testing using `@pytest.mark.parametrize`.

## 📂 Project Structure
```text
.
├── .github/workflows/  # CI/CD Pipeline
├── clients/            # OOP API Clients (Base, Auth, Booking)
├── models/             # Pydantic validation models
├── tests/              # Test suites
├── config.py           # Configuration handling (env vars)
├── pytest.ini          # Pytest config and markers
├── requirements.txt    # Dependencies
└── README.md
```

## ⚙️ Configuration (обязательно)

Перед запуском тестов необходимо задать переменные окружения — **в коде учётных данных нет**:

| Переменная | Описание | Где взять значение |
|---|---|---|
| `BASE_URL` | Адрес API | `https://restful-booker.herokuapp.com` |
| `USERNAME` | Пользователь для авторизации | Официальные креды демо-стенда RESTful Booker (см. репозиторий mark-russell/restful-booker) |
| `PASSWORD` | Пароль для авторизации | Там же |

**Локально:** скопируйте шаблон и заполните значения:
```bash
cp .env.example .env
```

**В GitHub Actions:** добавьте три Secrets в
`Settings -> Secrets and variables -> Actions`: `BASE_URL`, `USERNAME`, `PASSWORD`.
CI падает с понятной ошибкой на отдельном шаге проверки, если какой-то из них не задан,
а не с запутанным `Bad credentials` внутри теста.

> Примечание: для публичного стенда RESTful Booker подходят демо-креды
> `admin / password123` (проверено, сервер возвращает токен). Если стенд изменён
> или требует другие учётные данные — подставьте актуальные значения в Secrets.