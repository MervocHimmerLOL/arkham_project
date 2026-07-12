import pytest
from utilities.api_models import Detective


class TestCreateDetective:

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
            resp = await client.create_detective(detective_data)

            assert resp.status == 200

            data = await resp.json()
            detective_info = data[0]
            # Проверка структуры ответа
            assert "detective name" in detective_info
            assert "clue count" in detective_info

            # Проверка типов полей
            assert isinstance(detective_info["detective name"], str)
            assert isinstance(detective_info["clue count"], int)

            # Проверка значений
            assert detective_info["detective name"] == "TEST DATA10032"
            assert detective_info["clue count"] == 10
        finally:
            print("Вызываю delete_detective...")
            result = await client.delete_detective(detective_data)
            print(f"Результат удаления: {result.status}")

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
            await client.create_detective(detective_data)

            resp = await client.create_detective(detective_data)

            assert resp.status == 400

            data = await resp.json()
            assert 'detail' in data


        finally:
            print("Вызываю delete_detective...")
            result = await client.delete_detective(detective_data)
            print(f"Результат удаления: {result.status}")
