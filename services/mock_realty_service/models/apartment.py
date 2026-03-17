"""Pydantic модели для квартиры"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ApartmentBase(BaseModel):
    """Базовая модель квартиры"""

    city: str = Field(..., description='Город')
    address: str = Field(..., description='Адрес')
    rooms: int = Field(..., ge=1, le=10, description='Количество комнат')
    price: int = Field(..., gt=0, description='Цена в рублях')
    area: float = Field(..., gt=0, description='Площадь в м²')
    floor: int = Field(..., ge=1, description='Этаж')
    total_floors: int = Field(..., ge=1, description='Всего этажей')
    url: str = Field(..., description='Ссылка на объявление')


class ApartmentCreate(ApartmentBase):
    """Модель для создания квартиры"""

    pass


class Apartment(ApartmentBase):
    """Модель кваротиры с ID"""

    id: int = Field(..., description='Уникальный идентификатор')
    created_at: datetime = Field(default_factory=datetime.utcnow, description='Дата создания')
    updated_at: datetime = Field(default_factory=datetime.utcnow, description='Дата обновления')

    class Config:
        from_attributes = True
