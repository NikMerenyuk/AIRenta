"""Обработчик команды /search для поиска квартир по параметрам"""

import logging

from aiogram import types
from aiogram.filters import Command

from services.tg_bot_service.utils.apartment_formatter import format_apartments_list
from services.tg_bot_service.utils.api_client import realty_api_client
from services.tg_bot_service.utils.constants import INVALID_PARAMETER_MESSAGE, NO_APARTMENTS_FOUND, SEARCH_HELP_MESSAGE
from services.tg_bot_service.utils.search_parser import parse_search_params, validate_search_params

logger = logging.getLogger(__name__)


async def cmd_search(message: types.Message, command):
    """
    Обработчик команды /search
    Пример использования:
    /search city=Москва min_rooms=3, max_price=10000000
    """

    args_str = command.args

    if not args_str:
        await message.answer(SEARCH_HELP_MESSAGE)
        return

    try:
        params = parse_search_params(args_str)

        if not validate_search_params(params):
            await message.answer('❌ Некорректные значения параметров. Убедитесь, что числовые параметры положительны')
            return

        logger.info(f'Поиск квартир по параметрам: {params}')
        search_msg = await message.answer('🔍 Ищу подходящие квартиры...')
        apartments = await realty_api_client.get_apartments(params)

        if apartments is None:
            await search_msg.edit_text('❌ Произошла ошибка при обращении к серверу. Попробуйте позже')
            return
        elif not apartments:
            await search_msg.edit_text(NO_APARTMENTS_FOUND)
            return
        else:
            formatted_result = format_apartments_list(apartments)
            await search_msg.edit_text(formatted_result)

    except ValueError as e:
        error_msg = str(e).replace('{param}', args_str.split()[0] if args_str.split() else '')
        await message.answer(INVALID_PARAMETER_MESSAGE.format(param=args_str.split()[0] if args_str.split() else ''))
    except Exception as e:
        logger.error(f'Ошибка при обработке команды /search: {e}', exc_info=True)
        await message.answer('❌ Произошла внутренняя ошибка. Попробуйте позже.')
