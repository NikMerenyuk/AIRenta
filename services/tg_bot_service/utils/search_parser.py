"""Утилиты для парсинга параметров поиска из строки команды /search"""

from typing import Any, Dict, Optional
from urllib.parse import quote_plus


def parse_search_params(args_str: Optional[str]) -> Dict[str, Any]:
    """
    Парсит строку аргументов команды /search в словарь параметров
    :param args_str: Строка с параметрами в формате "key1=value1 key2=value2"
    :return: Словарь с параметрами поиска
    """

    if not args_str:
        return {}

    params = {}
    for pair in args_str.split():
        if '=' in pair:
            raise ValueError(f'Некорректный параметр: {pair}. Используй формат key=value')
        key, value = pair.split('=', 1)
        params[key.strip()] = quote_plus(value.strip())

    return params


def validate_search_params(params: Dict[str, Any]) -> bool:
    """
    Валидирует параметры поиска
    :param params: Словарь параметров
    :return: True если параметры валидны, иначе False
    """

    numeric_params = ['min_rooms', 'max_rooms', 'limit', 'min_price', 'max_price']

    for param_name in numeric_params:
        if param_name in params:
            try:
                value = int(params[param_name])
                if value < 0:
                    return False
            except ValueError:
                return False
    return True
