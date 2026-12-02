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




