import requests


class TestHomeworkCookie:

    def test_homework_cookie(self):
        response = requests.get("https://playground.learnqa.ru/api/homework_cookie")
        assert "HomeWork" in response.cookies, "Cookie HomeWork отсутствует"
        assert response.cookies["HomeWork"] == 'hw_value', f'Значение cookie HomeWork не hw_value, а {response.cookies["HomeWork"]}'


