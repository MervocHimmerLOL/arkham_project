import pytest
import allure
import json


@allure.epic("API")
@allure.feature("Получение списка локаций")
class TestGetLocations:

    @allure.title("Успешное получение списка локаций(ТЕСТ-КЕЙС 2)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.positive
    @pytest.mark.asyncio
    async def test_get_all_locations(self, client):
        """Тест: успешное получение списка локаций"""
        with allure.step("Отправить GET запрос на /locations"):
            resp = await client.get_locations()

        with allure.step("Проверить код состояния"):
            assert resp.status == 200

        data = await resp.json()
        assert isinstance(data, list)  # дополнительная проверка структуры

        # Проверка структуры каждого элемента
        with allure.step("Проверить тело ответа от сервера"):
            first_block = data[0]

            allure.attach(
                json.dumps(first_block, indent=4, ensure_ascii=False),
                name="Response Body: data[0]",
                attachment_type=allure.attachment_type.JSON
            )

            for item in first_block:
                assert isinstance(item, dict), f"Ожидался словарь, получено: {type(item)}"
                assert "location" in item, f"Ключ 'location' отсутствует в {item}"
                assert isinstance(item["location"], str)


@allure.epic("API")
@allure.feature("Получение списка детективов")
class TestGetDetevtives:

    @allure.title("Успешное получение списка Детективов(ТЕСТ-КЕЙС 1)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.positive
    @pytest.mark.asyncio
    async def test_get_all_detectives(self, client):
        """Тест: успешное получение списка детективов"""
        with allure.step("Отправить GET запрос на /detectives"):
            resp = await client.get_detectives()

        with allure.step("Проверить код состояния"):
            assert resp.status == 200

        data = await resp.json()
        assert isinstance(data, list)  # дополнительная проверка структуры

        with allure.step("Проверить тело ответа от сервера"):
            first_block = data[0]

            allure.attach(
                json.dumps(first_block, indent=4, ensure_ascii=False),
                name="Response Body: data[0]",
                attachment_type=allure.attachment_type.JSON
            )

            # Проверка структуры каждого элемента
            for item in data[0]:
                assert isinstance(item, dict)
                assert "detective name" in item
                assert isinstance(item["detective name"], str)
                assert "clue count" in item
                assert isinstance(item["clue count"], str)
