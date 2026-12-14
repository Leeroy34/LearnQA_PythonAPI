import allure
import pytest
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests


@allure.epic('Авторизация')
@allure.feature("Авторизация")
class TestUserAuth(BaseCase):
    exclude_params = {
        ("no_cookie"),
        ("no_token")
    }

    def setup_method(self):
        data = {
            "email": "vinkotov@example.com",
            'password': '1234',
        }
        response1 = MyRequests.post("user/login",data=data)

        self.auth_sid = self.get_cookie(response1, "auth_sid")
        self.token = self.get_headers(response1, "x-csrf-token")
        self.user_id_from_auth_method = self.get_json_value(response1, "user_id")

    @allure.description("Успешная авторизация по логину и паролю")
    @allure.severity(Severity.CRITICAL)
    def test_user_auth(self):

        response2 = MyRequests.get("user/auth", headers={"x-csrf-token": self.token},
                                 cookies={"auth_sid": self.auth_sid})

        Assertions.assert_json_value_by_name(response2, "user_id", self.user_id_from_auth_method,
                                             'Ожидаемый user_id не равен фактическому')

    @allure.description("Проверка авторизации без куки или токена")
    @pytest.mark.parametrize("condition", exclude_params)
    @allure.severity(Severity.CRITICAL)
    def test_negative_auth_check(self, condition):

        if condition == "no_cookie":
            response2 = MyRequests.get(
                "user/auth",
                headers={"x-csrf-token": self.token}
            )
        else:
            response2 = MyRequests.get(
                "user/auth",
                cookies={"auth_sid": self.auth_sid}
            )

        Assertions.assert_json_value_by_name(response2, "user_id", self.user_id_from_auth_method,
                                             f"Пользователь авторизован, не смотря на {condition}")
