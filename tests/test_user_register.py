import allure
import pytest
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests



@allure.feature("Регистрация пользователя")
class TestUserRegister(BaseCase):

    @allure.severity(Severity.NORMAL)
    def test_create_user_successfully(self):
        data = self.prepare_registration_data()

        response = MyRequests.post("user", data=data)

        Assertions.assert_code_status_response(response, 200)
        Assertions.assert_json_has_key(response, "id")



    @allure.severity(Severity.NORMAL)
    def test_create_user_with_existing_email(self):
        email = "vinkotov@example.com"
        data = self.prepare_registration_data(email)

        response = MyRequests.post("user", data=data)

        Assertions.assert_code_status_response(response, 400)
        Assertions.assert_response_text(response, f"Users with email '{email}' already exists")


    @allure.severity(Severity.NORMAL)
    def test_create_user_with_invalid_email(self):
        email = "vinkotovexample.ru"
        data = self.prepare_registration_data(email)

        response = MyRequests.post("user", data=data)
        Assertions.assert_code_status_response(response, 400)
        Assertions.assert_response_text(response, "Invalid email format")


    @allure.severity(Severity.NORMAL)
    def test_create_user_with_one_symbol(self):
        data = self.prepare_registration_data()
        data["firstName"] = "a"

        response = MyRequests.post("user", data=data)
        Assertions.assert_code_status_response(response, 400)
        Assertions.assert_response_text(response, "The value of 'firstName' field is too short")


    @allure.severity(Severity.NORMAL)
    def test_create_user_with_long_name(self):
        data = self.prepare_registration_data()
        data["firstName"] = "a" * 251

        response = MyRequests.post("user", data=data)
        Assertions.assert_code_status_response(response, 400)
        Assertions.assert_response_text(response, "The value of 'firstName' field is too long")


    @pytest.mark.parametrize("field", ["password", "username", "firstName", "lastName", "email"])
    @allure.severity(Severity.NORMAL)
    def test_create_user_without_required_field(self, field):
        data = self.prepare_registration_data()
        del data[field]

        response = MyRequests.post("user", data=data)
        Assertions.assert_code_status_response(response, 400)
        Assertions.assert_response_text(response, f"The following required params are missed: {field}")
