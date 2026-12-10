import allure
import pytest

@allure.epic("Домашнее задание Jenkins")
@allure.feature("Успешные сценарии")
class TestPass:

    @allure.story("Базовые проверки")
    @allure.title("Тест, который просто проходит")
    def test_pass(self):
        with allure.step("Проверяем, что True это True"):
            assert True

    @allure.story("Базовые проверки")
    @allure.title("Параметризованный успешный тест {i}")
    @pytest.mark.parametrize("i", range(1, 15))
    def test_pass_parametrized(self, i):
        with allure.step(f"Выполняем проверку номер {i}"):
            assert i > 0

