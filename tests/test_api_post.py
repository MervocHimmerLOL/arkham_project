import pytest
from utilities.api_models import Detective
import allure
import json


@allure.epic("API")
@allure.feature("Создание детектива")
class TestCreateDetective:

    @allure.title("Создание детектива с валидными данными(ТЕСТ-КЕЙС 3)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.positive
    @pytest.mark.asyncio
    async def test_create_new_detective(self, client):
        """Тест: успешное создание нового детектива"""
        detective_data = Detective(
            name="TEST DATA10032",
            clue_count=10,
            location_id=1
        )
        try:
            with allure.step("Отправить POST запрос на /new_detective"):
                resp = await client.create_detective(detective_data)

            with allure.step("Проверить код состояния"):
                assert resp.status == 200

            data = await resp.json()
            with allure.step("Проверить тело ответа от сервера"):
                detective_info = data[0]
                allure.attach(
                    json.dumps(detective_info, indent=4, ensure_ascii=False),
                    name='Response Body[0]',
                    attachment_type=allure.attachment_type.JSON
                )
                # Проверка структуры ответа
                assert "detective name" in detective_info
                assert "clue count" in detective_info

            # Проверка типов полей и значения полей
            with allure.step("Проверить структуру ответа"):
                assert isinstance(detective_info["detective name"], str)
                assert isinstance(detective_info["clue count"], int)
                assert detective_info["detective name"] == "TEST DATA10032"
                assert detective_info["clue count"] == 10
        finally:
            print("Вызываю delete_detective...")
            result = await client.delete_detective(detective_data)
            print(f"Результат удаления: {result.status}")

    @allure.title("Создание детектива с невалидными данными(ТЕСТ-КЕЙС 4)")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.negative
    @pytest.mark.asyncio
    async def test_create_existing_detective(self, client):
        """Тест: создание существующего детектива"""
        detective_data = Detective(
            name="TEST DATA100321",
            clue_count=11,
            location_id=1
        )
        try:
            with allure.step("Отправить POST запрос на /new_detective"):
                await client.create_detective(detective_data)

            resp = await client.create_detective(detective_data)

            with allure.step("Проверить код состояния"):
                assert resp.status == 400

            data = await resp.json()
            with allure.step("Проверить тело ответа от сервера"):
                allure.attach(
                    json.dumps(data, indent=4, ensure_ascii=False),
                    name='Response Body[0]',
                    attachment_type=allure.attachment_type.JSON
                )
                assert 'detail' in data


        finally:
            print("Вызываю delete_detective...")
            result = await client.delete_detective(detective_data)
            print(f"Результат удаления: {result.status}")
