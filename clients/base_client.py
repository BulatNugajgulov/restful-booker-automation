import allure
import requests


class BaseClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.session()
        self.timeout = 10

    def _request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"{method} {endpoint}"):
            response = self.session.request(method, url, timeout=self.timeout, **kwargs)
            allure.attach(
                str(response.request.body),
                name="Request Body",
                attachment_type=allure.attachment_type.TEXT
            )
            allure.attach(
                response.text,
                name="Response Body",
                attachment_type=allure.attachment_type.JSON
            )
            return response
