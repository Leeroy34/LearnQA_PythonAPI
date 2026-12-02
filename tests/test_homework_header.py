import requests


class TestHomeworkHeader:

    def test_homework_cookie(self):
        response = requests.get("https://playground.learnqa.ru/api/homework_header")
        assert "x-secret-homework-header" in response.headers, "Заголовок x-secret-homework-header отсутствует"
        assert response.headers["x-secret-homework-header"] == 'Some secret value', f'Неверное значение header: {response.headers["x-secret-homework-header"]}'


