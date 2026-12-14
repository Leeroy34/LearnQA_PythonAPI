import allure
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests


@allure.feature("Редактирование профиля")
class TestUSerEdit(BaseCase):
    @allure.severity(Severity.NORMAL)
    def test_edit_just_created_user(self):
        # REGISTER
        register_data = self.prepare_registration_data()
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)
        Assertions.assert_json_has_key(response1, "id")

        email = register_data["email"]
        first_name = register_data["firstName"]
        password = register_data["password"]
        user_id = self.get_json_value(response1, "id")

        # LOGIN
        login_data = {"email": email,
                      "password": password}

        response2 = MyRequests.post("user/login", data=login_data)

        auth_sid = self.get_cookie(response2, "auth_sid")
        token = self.get_headers(response2, 'x-csrf-token')

        # EDIT
        new_name = 'Changed name'

        response3 = MyRequests.put(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid},
                                   data={"firstName": new_name})

        Assertions.assert_code_status_response(response3, 200)

        # GET
        response4 = MyRequests.get(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid})

        Assertions.assert_json_value_by_name(response4, "firstName", new_name, f"Неверное имя после редактирования")

    @allure.severity(Severity.CRITICAL)
    def test_edit_user_without_auth(self):
        # REGISTER
        register_data = self.prepare_registration_data()
        register_data["email"] = "guest." + register_data["email"]
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)

        email = register_data["email"]
        password = register_data["password"]
        user_id = self.get_json_value(response1, "id")

        # EDIT
        new_name = 'Changed name'
        response2 = MyRequests.put(f"user/{user_id}", data={"firstName": new_name})

        Assertions.assert_code_status_response(response2, 400)

        # LOGIN
        login_data = {"email": email,
                      "password": password}

        response3 = MyRequests.post("user/login", data=login_data)

        auth_sid = self.get_cookie(response3, "auth_sid")
        token = self.get_headers(response3, 'x-csrf-token')

        # GET
        response4 = MyRequests.get(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid})

        Assertions.assert_code_status_response(response4, 200)
        for field in ("username", "email", "firstName", "lastName"):
            assert self.get_json_value(response4, field) == register_data[field], f"Поле {field} изменилось"

    @allure.severity(Severity.CRITICAL)
    def test_edit_user_as_another_user(self):
        # REGISTER
        register_data = self.prepare_registration_data()
        register_data["email"] = "target." + register_data["email"]
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)

        email = register_data["email"]
        password = register_data["password"]
        user_id = self.get_json_value(response1, "id")

        # REGISTER ANOTHER USER
        editor_data = self.prepare_registration_data()
        editor_data["email"] = "editor." + editor_data["email"]
        response2 = MyRequests.post("user", data=editor_data)

        Assertions.assert_code_status_response(response2, 200)

        # LOGIN AS ANOTHER USER
        login_data = {"email": editor_data["email"],
                      "password": editor_data["password"]}

        response3 = MyRequests.post("user/login", data=login_data)

        auth_sid = self.get_cookie(response3, "auth_sid")
        token = self.get_headers(response3, 'x-csrf-token')

        # EDIT
        new_name = 'Changed name'
        response4 = MyRequests.put(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid},
                                   data={"firstName": new_name})

        Assertions.assert_code_status_response(response4, 400)

        # LOGIN AS OWNER
        login_data = {"email": email,
                      "password": password}

        response5 = MyRequests.post("user/login", data=login_data)

        auth_sid = self.get_cookie(response5, "auth_sid")
        token = self.get_headers(response5, 'x-csrf-token')

        # GET
        response6 = MyRequests.get(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid})

        Assertions.assert_code_status_response(response6, 200)
        for field in ("username", "email", "firstName", "lastName"):
            assert self.get_json_value(response6, field) == register_data[field], f"Поле {field} изменилось"

    @allure.severity(Severity.NORMAL)
    def test_edit_user_with_invalid_email(self):
        # REGISTER
        register_data = self.prepare_registration_data()
        register_data["email"] = "email." + register_data["email"]
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)

        email = register_data["email"]
        password = register_data["password"]
        user_id = self.get_json_value(response1, "id")

        # LOGIN
        login_data = {"email": email,
                      "password": password}

        response2 = MyRequests.post("user/login", data=login_data)

        auth_sid = self.get_cookie(response2, "auth_sid")
        token = self.get_headers(response2, 'x-csrf-token')

        # EDIT
        new_email = "learnqaexample.com"
        response3 = MyRequests.put(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid},
                                   data={"email": new_email})

        Assertions.assert_code_status_response(response3, 400)
        assert self.get_json_value(response3, "error") == "Invalid email format"

        # GET
        response4 = MyRequests.get(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid})

        Assertions.assert_code_status_response(response4, 200)
        for field in ("username", "email", "firstName", "lastName"):
            assert self.get_json_value(response4, field) == register_data[field], f"Поле {field} изменилось"

    @allure.severity(Severity.NORMAL)
    def test_edit_user_with_one_symbol_first_name(self):
        # REGISTER
        register_data = self.prepare_registration_data()
        register_data["email"] = "name." + register_data["email"]
        response1 = MyRequests.post("user", data=register_data)

        Assertions.assert_code_status_response(response1, 200)

        email = register_data["email"]
        password = register_data["password"]
        user_id = self.get_json_value(response1, "id")

        # LOGIN
        login_data = {"email": email,
                      "password": password}

        response2 = MyRequests.post("user/login", data=login_data)

        auth_sid = self.get_cookie(response2, "auth_sid")
        token = self.get_headers(response2, 'x-csrf-token')

        # EDIT
        new_name = "a"
        response3 = MyRequests.put(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid},
                                   data={"firstName": new_name})

        Assertions.assert_code_status_response(response3, 400)
        assert self.get_json_value(response3, "error") == "The value for field `firstName` is too short"

        # GET
        response4 = MyRequests.get(f"user/{user_id}", headers={"x-csrf-token": token},
                                   cookies={"auth_sid": auth_sid})

        Assertions.assert_code_status_response(response4, 200)
        for field in ("username", "email", "firstName", "lastName"):
            assert self.get_json_value(response4, field) == register_data[field], f"Поле {field} изменилось"
