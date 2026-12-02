

class TestShortPhrase():


    def test_short_phrase(self):
        phrase = input("Введите фразу: ")
        assert len(phrase) < 15, "Фраза содержит 15 или более символов"