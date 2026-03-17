"""Обработчик команды /get_apartments для получения всех квартир"""

import logging

from aiogram import types
from aiogram.filters import Command

from services.tg_bot_service.utils.apartment_formatter import format_apartments_list
from services.tg_bot_service.utils.api_client import realty_api_client
from services.tg_bot_service.utils.constants import (
    ERROR_LOADING_APARTMENTS,
    GET_ALL_HELP_MESSAGE,
    LOADING_APARTMENTS,
    NO_APARTMENTS_FOUND,
)

logger = logging.getLogger(__name__)


async def cmd_get_apartments(message: types.Message):
    """
    Обработчик команды /get_apartments.
    Возвращает все доступные квартиры без фильтрации
    """

    try:
        logger.info(f'Пользователь {message.from_user.id} запросил все квартиры')

        loading_msg = await message.answer(LOADING_APARTMENTS)
        apartments = await realty_api_client.search_apartments({})

        if apartments is None:
            await loading_msg.edit_text(ERROR_LOADING_APARTMENTS)
            return
        elif not apartments:
            await loading_msg.edit_text(NO_APARTMENTS_FOUND)
            return
        else:
            formatted_result = format_apartments_list(apartments, limit=3)
            await loading_msg.edit_text(formatted_result)

            if len(apartments) > 3:
                additional_msg = f'\n... и ещё {len(apartments) - 3} квартир(ы)'
                await message.answer(additional_msg)

    except Exception as e:
        logger.error(f'Ошибка при обработке команды /get_apartments {e}', exc_info=True)
        await message.answer(ERROR_LOADING_APARTMENTS)
