"""Сервисный слой для работы с квартирами"""

import asyncio
import logging
from datetime import datetime
from random import choice, randint
from typing import List, Optional

from services.mock_realty_service.models.apartment import Apartment

logger = logging.getLogger(__name__)


class ApartmentService:
    """сервис для работы с квартирами"""

    def __init__(self):
        self._id_counter = 1

    async def generate_mock_apartment(self) -> Apartment:
        """Генерирует случайную квартиру"""

        await asyncio.sleep(randint(2, 7) / 10)

        cities = ['Москва', 'Санкт-Петербург', 'Новосибирск', 'Екатеринбург', 'Казань']
        streets = ['Ленина', 'Советская', 'Центральная', 'Пушкина', 'Гагарина']

        apartment = Apartment(
            id=self._id_counter,
            city=choice(cities),
            address=f'ул. {streets[randint(0, len(streets) - 1)]}, д. {randint(1, 50)}, кв. {randint(1, 200)}',
            rooms=randint(1, 5),
            price=randint(3_000_000, 50_000_000),
            area=round(25 + randint(0, 100), 1),
            floor=randint(1, 20),
            total_floors=randint(5, 25),
            url=f'https://example.com/apartment/{self._id_counter}',
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )

        self._id_counter += 1
        return apartment

    async def get_apartments(
        self,
        city: Optional[str] = None,
        min_rooms: int = 1,
        max_rooms: int = 5,
        min_price: Optional[int] = None,
        max_price: Optional[int] = None,
        limit: int = 10,
        offset: int = 0,
    ) -> list[Apartment]:
        """
        Получает квартиры с фильтрацией и пагинацией
        :return: Список квартир
        """

        logger.info(f'Поиск квартир: city={city}, min_rooms={min_rooms}, max_rooms={max_rooms}, limit={limit}')

        apartments = []

        generated_count = 0
        while len(apartments) < limit + offset:
            apt = await self.generate_mock_apartment()
            generated_count += 1

            if city and apt.city.lower() != city.lower():
                continue
            if not (min_rooms <= apt.rooms < max_rooms):
                continue
            if min_price and apt.price < min_price:
                continue
            if max_price and apt.price > max_price:
                continue

            apartments.append(apt)

        return apartments[offset : offset + limit]


apartment_service = ApartmentService()
