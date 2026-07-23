import pytest
from tg_bot import format_locations, format_detectives
import allure


@allure.epic("TG-Bot")
@allure.feature("Unit-тесты")
class TestUnit:
    @allure.title("Валидное форматирование списка локаций")
    @pytest.mark.positive
    def test_format_locations_success(self):
        locations = [{"location": "London"}, {"location": "Paris"}]
        expected = "Доступные локации:\n\n- London\n- Paris\n"
        assert format_locations(locations) == expected

    @allure.title("Валидное форматирование списка детективов")
    @pytest.mark.positive
    def test_format_detective_success(self):
        detectives = [{"detective name": "Holmes", "clue count": 5}]
        expected = 'Информация о детективах:\n\n- Детектив Holmes, улики — 5 шт.\n'
        assert format_detectives(detectives) == expected

    @allure.title("Невалидное форматирование списка локаций")
    @pytest.mark.negative
    def test_format_locations_empty(self):
        assert format_locations([]) == "Локации не найдены"

    @allure.title("Невалидное форматирование списка детективов")
    @pytest.mark.negative
    def test_format_detectives_empty(self):
        assert format_detectives([]) == 'Детективы не найдены'
