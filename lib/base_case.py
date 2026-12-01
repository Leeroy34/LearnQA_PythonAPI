from requests import Response
import json.decoder


class BaseCase:
    def get_cookie(self, response: Response, cookie_name):
        assert cookie_name in response.cookies, f"Cookie в ответе не найдены {cookie_name}"
        return response.cookies[cookie_name]

    def get_headers(self, response: Response, headers_name):
        assert headers_name in response.headers, f"Нет заголовков {headers_name}"
        return response.headers[headers_name]

    def get_json_value(self, response: Response, name):
        try:
            response_as_dict = response.json()
        except json.decoder.JSONDecodeError:
            assert False, f"Ответ не в формате JSON. Ответ в формате {response.text}"

        assert name in response_as_dict, f"Ответ JSON не содержит ключа {name}"

        return response_as_dict[name]
