import allure
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests

@allure.feature("Просмотр профиля")
class TestUserGet(BaseCase):
    @allure.severity(Severity.CRITICAL)
    def test_get_user_details_not_auth(self):
        response = MyRequests.get("user/2")
        Assertions.assert_json_has_key(response, "username")
        Assertions.assert_json_has_no_key(response, "email")
        Assertions.assert_json_has_no_key(response, "firstName")
        Assertions.assert_json_has_no_key(response, "lastName")


    @allure.severity(Severity.NORMAL)
    def test_get_user_details_auth_as_same_user(self):
        data = {
            "email": "vinkotov@example.com",
            "password": "1234",
        }

        response1 = MyRequests.post( "user/login", data=data)

        auth_sid = self.get_cookie(response1, "auth_sid")
        token = self.get_headers(response1, "x-csrf-token")
        user_id_from_auth_method = self.get_json_value(response1, "user_id")

        response2 = MyRequests.get(f"user/{user_id_from_auth_method}",
                                          headers={'x-csrf-token': token},
                                          cookies={'auth_sid': auth_sid})


        expected_fields = ['username', 'email', 'firstName', 'lastName']
        Assertions.assert_json_has_keys(response2, expected_fields)


    @allure.severity(Severity.CRITICAL)
    def test_get_user_details_auth_as_another_user(self):
        register_data = self.prepare_registration_data()
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)
        other_user_id = self.get_json_value(response1, "id")

        login_data = {
            "email": "vinkotov@example.com",
            "password": "1234",
        }
        response2 = MyRequests.post("user/login", data=login_data)

        Assertions.assert_code_status_response(response2, 200)

        auth_user_id = self.get_json_value(response2, "user_id")
        assert str(auth_user_id) != str(other_user_id)

        auth_sid = self.get_cookie(response2, "auth_sid")
        token = self.get_headers(response2, "x-csrf-token")


        response3 = MyRequests.get(f"user/{other_user_id}",
                                   headers={'x-csrf-token': token},
                                   cookies={'auth_sid': auth_sid})

        Assertions.assert_code_status_response(response3, 200)
        assert response3.json() == {"username": register_data["username"]}
