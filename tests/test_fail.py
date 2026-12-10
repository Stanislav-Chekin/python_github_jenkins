import allure
import pytest

@allure.epic("Домашнее задание Jenkins")
@allure.feature("Негативные сценарии")
class TestFail:

    @allure.story("Ожидаемые падения")
    @allure.title("Тест, который падает {i}")
    def test_fail(self, i=1):
        with allure.step("Подготовка данных"):
            a = 1
            b = 2
        with allure.step("Проверка, которая упадет"):
            assert a + b == 4, "Сумма не равна 4!"

    # Создадим несколько тестов через генератор, чтобы не писать 7 раз
    @allure.story("Ожидаемые падения")
    @allure.title("Тест на падение (Вариант {variant})")
    @pytest.mark.parametrize("variant", range(2, 8))
    def test_fail_variants(self, variant):
        with allure.step("Выполняем сломанную проверку"):
            assert False, f"Искусственное падение №{variant}"

