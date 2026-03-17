"""Утилиты для форматирования информации о квартирах"""

from typing import Any, Dict, List

from services.tg_bot_service.utils.constants import APARTMENT_LIST_HEADER, NO_APARTMENTS_FOUND


def format_apartment(apartment: Dict[str, Any]) -> str:
    """
    Форматирует информацию об одной квартире для вывода в телеграм
    :param apartment: Словарь с информацией о квартире
    :return: Отформатированная строка
    """

    template = (
        '\n🏢 <b>{city}</b>, {rooms}-комнатная\n'
        '📍 Адрес: {address}\n'
        '💰 Цена: {price:,} ₽\n'
        '📏 Площадь: {area} м²\n'
        '🛏️ Этаж: {floor}/{total_floors}\n'
        '🔗 Ссылка: {url}'
    )

    formatted_data = {
        'city': apartment.get('city', 'Не указан'),
        'rooms': apartment.get('rooms', 'Не указано'),
        'address': apartment.get('address', 'Не указан'),
        'price': apartment.get('price', 'Не указана'),
        'area': apartment.get('area', 'Не указана'),
        'floor': apartment.get('floor', 'Не указан'),
        'total_floors': apartment.get('total_floor', 'Не указано'),
        'url': apartment.get('url', 'Нет ссылки'),
    }

    return template.format(**formatted_data)


def format_apartments_list(apartments: List[Dict[str, Any]], limit: int = 5) -> str:
    """
    Форматирует список квартир для вывода в телеграм
    :param apartments: Список квартир
    :param limit: Максимальное количество квартир для отображения
    :return: Отформатированная строка со списком квартир
    """

    if not apartments:
        return NO_APARTMENTS_FOUND

    apartments = apartments[:limit]
    result = [APARTMENT_LIST_HEADER]

    for i, apartment in enumerate(apartments, 1):
        result.append(f'\n{i}. {format_apartment(apartment)}')
        result.append('-' * 30)

    return '\n'.join(result)
