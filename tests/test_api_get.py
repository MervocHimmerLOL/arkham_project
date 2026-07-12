import pytest


class TestGetLocations:

    @pytest.mark.positive
    @pytest.mark.asyncio
    async def test_get_all_locations(self, client):
        """Тест: успешное получение списка локаций"""
        resp = await client.get_locations()

        assert resp.status == 200

        data = await resp.json()
        assert isinstance(data, list)  # дополнительная проверка структуры

        # Проверка структуры каждого элемента
        for item in data[0]:
            assert isinstance(item, dict)
            assert "location" in item
            assert isinstance(item["location"], str)


class TestGetDetevtives:

    @pytest.mark.positive
    @pytest.mark.asyncio
    async def test_get_all_detectives(self, client):
        """Тест: успешное получение списка локаций"""
        resp = await client.get_detectives()

        assert resp.status == 200

        data = await resp.json()
        assert isinstance(data, list)  # дополнительная проверка структуры

        # Проверка структуры каждого элемента
        for item in data[0]:
            assert isinstance(item, dict)
            assert "detective name" in item
            assert isinstance(item["detective name"], str)
            assert "clue count" in item
            assert isinstance(item["clue count"], str)
