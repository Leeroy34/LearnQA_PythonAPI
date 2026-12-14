import allure
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests


@allure.feature("Удаление пользователя")
class TestUserDelete(BaseCase):
    @allure.severity(Severity.CRITICAL)
    def test_delete_protected_user(self):
        # LOGIN
        login_data = {"email": "vinkotov@example.com",
                      "password": "1234"}
        response1 = MyRequests.post("user/login", data=login_data)

        Assertions.assert_code_status_response(response1, 200)
        auth_sid = self.get_cookie(response1, "auth_sid")
        token = self.get_headers(response1, "x-csrf-token")

        # DELETE
        response2 = MyRequests.delete("user/2", headers={"x-csrf-token": token},
                                      cookies={"auth_sid": auth_sid})

        Assertions.assert_code_status_response(response2, 400)

        # GET
        response3 = MyRequests.get("user/2")

        Assertions.assert_code_status_response(response3, 200)

    @allure.severity(Severity.NORMAL)
    def test_delete_just_created_user(self):
        # REGISTER
        register_data = self.prepare_registration_data()
        register_data["email"] = "delete." + register_data["email"]
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)
        user_id = self.get_json_value(response1, "id")

        # LOGIN
        login_data = {"email": register_data["email"],
                      "password": register_data["password"]}
        response2 = MyRequests.post("user/login", data=login_data)

        Assertions.assert_code_status_response(response2, 200)
        auth_sid = self.get_cookie(response2, "auth_sid")
        token = self.get_headers(response2, "x-csrf-token")

        # DELETE
        response3 = MyRequests.delete(f"user/{user_id}", headers={"x-csrf-token": token},
                                      cookies={"auth_sid": auth_sid})

        Assertions.assert_code_status_response(response3, 200)

        # GET
        response4 = MyRequests.get(f"user/{user_id}")

        Assertions.assert_code_status_response(response4, 404)

    @allure.severity(Severity.CRITICAL)
    def test_delete_user_as_another_user(self):
        # REGISTER
        register_data = self.prepare_registration_data()
        register_data["email"] = "delete-target." + register_data["email"]
        register_data["username"] = "deleteTarget"
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)
        user_id = self.get_json_value(response1, "id")

        # REGISTER ANOTHER USER
        other_data = self.prepare_registration_data()
        other_data["email"] = "delete-other." + other_data["email"]
        response2 = MyRequests.post("user", data=other_data)

        Assertions.assert_code_status_response(response2, 200)

        # LOGIN AS ANOTHER USER
        login_data = {"email": other_data["email"],
                      "password": other_data["password"]}
        response3 = MyRequests.post("user/login", data=login_data)

        Assertions.assert_code_status_response(response3, 200)
        auth_sid = self.get_cookie(response3, "auth_sid")
        token = self.get_headers(response3, "x-csrf-token")

        # DELETE
        response4 = MyRequests.delete(f"user/{user_id}", headers={"x-csrf-token": token},
                                      cookies={"auth_sid": auth_sid})

        Assertions.assert_code_status_response(response4, 400)

        # GET
        response5 = MyRequests.get(f"user/{user_id}")

        Assertions.assert_code_status_response(response5, 200)
        username = self.get_json_value(response5, "username")
        assert username == register_data["username"], f"Неверный username после DELETE: {username}"
