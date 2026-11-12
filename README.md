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