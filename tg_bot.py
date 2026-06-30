# bot.py
import asyncio
import logging
import shlex
from aiogram import Bot, Dispatcher, types
from aiogram.filters.command import Command
from pydantic import ValidationError

from utilities.http_client import ApiClient
from utilities.api_models import Detective

API_BASE_URL = "http://localhost:8000"
BOT_TOKEN = '8664447680:AAHWl9_aPtPn5wda2do6UZgLBShN1biDXc0'

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
api_client = ApiClient(base_url=API_BASE_URL)


def format_locations(locations: list) -> str:
    if not locations:
        return "Локации не найдены"
    result = "Доступные локации:\n\n"
    for loc in locations:
        name = loc.get('location', 'Без названия')
        result += f"- {name}\n"
    return result


def format_detectives(detectives: list) -> str:
    if not detectives:
        return "Детективы не найдены"
    result = "Информация о детективах:\n\n"
    for det in detectives:
        name = det.get('detective name', 'Неизвестный')
        clues = det.get('clue count', 0)
        result += f"- Детектив {name}, улики — {clues} шт.\n"
    return result


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Команды:\n/locations\n/detectives")


@dp.message(Command('locations'))
async def cmd_locations(message: types.Message):
    response = await api_client.get_locations()
    if response.status == 200:
        data = await response.json()
        locations = data[0] if isinstance(data, list) else data
        await message.answer(format_locations(locations))
    else:
        await message.answer(f"Ошибка API: статус {response.status}")


@dp.message(Command('detectives'))
async def cmd_detectives(message: types.Message):
    response = await api_client.get_detectives()
    if response.status == 200:
        data = await response.json()
        detectives = data[0] if isinstance(data, list) else data
        await message.answer(format_detectives(detectives))
    else:
        await message.answer(f"Ошибка API: статус {response.status}")


@dp.message(Command('create_detective'))
async def cmd_create_detective(message: types.Message):
    try:
        parts = shlex.split(message.text)
        if len(parts) != 4:
            return await message.answer(
                'Слишком много аргументов, сообщение должно соответствовать следующему шаблону: "Имя Фамилия" 1 1')
        _, name, clue_count, location_id = parts
        try:
            data = Detective(name=name, clue_count=int(clue_count), location_id=int(location_id))
        except (ValidationError, ValueError, TypeError) as e:
            return await message.answer(f"Ошибка валидации: {e}")
        response = await api_client.create_detective(data)
        if response.status == 200:
            await message.answer("Детектив успешно создан!")
        else:
            error_data = await response.json()
            detail = error_data.get('detail', 'Нет описания ошибки')
            return await message.answer(f'Ошибка {response.status}: {detail}')
    except Exception as e:
        return await message.answer(f'Что то не так {e}')


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    try:
        await dp.start_polling(bot)
    finally:
        await api_client.close()  # Обязательно закрываем сессию


if __name__ == "__main__":
    asyncio.run(main())
