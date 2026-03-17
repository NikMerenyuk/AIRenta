"""Схемы для API запросов и ответов"""

from typing import Optional

from pydantic import BaseModel, Field


class ApartmentSearchRequest(BaseModel):
    """Схема для параметров посика квартир"""

    city: Optional[str] = Field(None, description='Город для поиска')
    min_rooms: int = Field(1, ge=1, le=10, description='Минимальное количество комнат')
    max_rooms: int = Field(5, ge=1, le=10, description='Максимальное количество комнат')
    min_price: Optional[int] = Field(None, gt=0, description='Минимальная цена')
    max_price: Optional[int] = Field(None, gt=0, description='Максимальная цена')
    limit: int = Field(10, ge=1, le=100, description='Максимальное количество результатов')
    offset: int = Field(0, ge=0, description='Смещение для пагинации')


class ApartmentResponse(BaseModel):
    """Схема для ответа с квартирой"""

    success: bool = Field(True, description='Успешность запроса')
    data: list = Field(..., description='Список квартир')
    count: int = Field(..., description='Общее количество найденных квартир')


class HealthCheckResponse(BaseModel):
    """Схема для проверки состояния сервиса"""

    status: str = Field('ok', description='Статус сервиса')
    timestamp: str = Field(..., description='Временная метка')
