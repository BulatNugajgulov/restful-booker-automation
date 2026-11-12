import pytest

from clients.auth_client import AuthClient
from config import Config


@pytest.fixture
def auth_client():
    return AuthClient(base_url=Config.BASE_URL)


def test_get_token(auth_client):
    token = auth_client.get_token()
    assert token is not None
    assert isinstance(token, str)
    assert len(token) > 10