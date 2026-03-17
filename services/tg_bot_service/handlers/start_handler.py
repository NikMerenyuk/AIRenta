from aiogram import types

from services.tg_bot_service.utils.constants import WELCOME_MESSAGE


async def cmd_start(message: types.Message):
    """Обработчик команды /start"""
    await message.answer(WELCOME_MESSAGE)
