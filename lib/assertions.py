from requests import Response
import json.decoder


class Assertions:
    @staticmethod
    def assert_json_value_by_name(response: Response, name, expected_value, error_message):
        try:
            response_as_dict = response.json()
        except json.decoder.JSONDecodeError:
            assert False, f"Ответ не в формате JSON. Ответ {response.text}"
            assert name in response_as_dict, f"JSON ответа не имеет ключа {name}"
            assert response_as_dict[name] == expected_value, error_message

    @staticmethod
    def assert_json_has_key(response: Response, name):
        try:
            response_as_dict = response.json()
        except json.decoder.JSONDecodeError:
            assert False, f"Ответ не в формате JSON. Ответ {response.text}"
            assert name in response_as_dict, f"JSON ответа не имеет ключа {name}"

    @staticmethod
    def assert_json_has_keys(response: Response, names:list):
        try:
            response_as_dict = response.json()
        except json.decoder.JSONDecodeError:
            assert False, f"Ответ не в формате JSON. Ответ {response.text}"

        for name in names:
            assert name in response_as_dict, f"JSON ответа не имеет ключа {name}"

    @staticmethod
    def assert_code_status_response(response: Response, expected_status_code):
        assert response.status_code == expected_status_code, \
            f"Неверный статус код ответа: Ожидаемый {expected_status_code}. Получено: {response.status_code}"


    @staticmethod
    def assert_json_has_no_key(response: Response, name):
        try:
            response_as_dict = response.json()
        except json.decoder.JSONDecodeError:
            assert False, f"Ответ не в формате JSON. Ответ {response.text}"
            assert name not in response_as_dict, f"JSON ответа не должен иметь ключ {name}, но он есть"

    @staticmethod
    def assert_response_text(response, expected_text):
        assert response.text == expected_text, (
            f"Ожидаемый текст ошибки: {expected_text}, фактический: {response.text}"
        )
