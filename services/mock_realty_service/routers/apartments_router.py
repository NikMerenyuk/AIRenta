"""Маршрут для работы с квартирами"""

import logging
from typing import List

from fastapi import APIRouter, HTTPException, Query

from services.mock_realty_service.models.apartment import Apartment
from services.mock_realty_service.services.apartment_service import apartment_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix='/apartments', tags=['Apartments'])


@router.get('/', response_model=List[Apartment])
async def get_apartments(
    city: str = Query(None, description='Город для поиска'),
    min_rooms: int = Query(1, ge=1, le=10, description='Минимальное количество комнат'),
    max_rooms: int = Query(5, ge=1, le=10, description='Максимальное количество комнат'),
    min_price: int = Query(None, gt=0, description='Минимальная цена'),
    max_price: int = Query(None, gt=0, description='Максимальная цена'),
    limit: int = Query(10, ge=1, le=100, description='Количество результатов'),
    offset: int = Query(0, ge=0, description='Смещение для пагинации'),
) -> List[Apartment]:
    """
    Получить список квартир с фильтрацией
    Returns:
        Список квартир
    """
    try:
        logger.info(f'Запрос на получение квартир: {locals()}')

        apartments = await apartment_service.get_apartments(
            city=city,
            min_rooms=min_rooms,
            max_rooms=max_rooms,
            min_price=min_price,
            max_price=max_price,
            limit=limit,
            offset=offset,
        )

        logger.info(f'Найдено {len(apartments)} квартир')
        return apartments

    except ValueError as e:
        logger.error(f'Ошибка валидации параметров: {e}')
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        logger.error(f'Ошибка при получении квартир: {e}', exc_info=True)
        raise HTTPException(status_code=500, detail='Внутренняя ошибка сервера')


@router.get('/{apartment_id}', response_model=Apartment)
async def get_apartment(apartment_id: int) -> Apartment:
    """
    Получить квартиру по ID
    Returns:
        Информация о квартире
    """
    try:
        # Тестово генерируем квартиру с нужным ID, в будущем измениться на запрос к базе
        apartment = await apartment_service.generate_mock_apartment()
        apartment.id = apartment_id

        return apartment
    except Exception as e:
        logger.error(f'Ошибка при получении квартиры {apartment_id}: {e}', exc_info=True)
        raise HTTPException(status_code=500, detail='Внутренняя ошибка сервера')
