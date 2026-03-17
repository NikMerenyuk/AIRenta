"""Маршрут для проверки состояния сервиса"""

import logging
from datetime import datetime

from fastapi import APIRouter
from starlette import status

from services.mock_realty_service.schemas.apartment_schemas import HealthCheckResponse

logger = logging.getLogger(__name__)

router = APIRouter(tags=['HealthCheck'])


@router.get('/health', response_model=HealthCheckResponse, status_code=status.HTTP_200_OK)
async def health_check() -> HealthCheckResponse:
    """
    Проверка состояния сервиса.

    Returns:
        Статус сервиса
    """
    try:
        timestamp = datetime.utcnow().isoformat()
        logger.debug(f'Health check request at {timestamp}')

        return HealthCheckResponse(status='ok', timestamp=timestamp)
    except Exception as e:
        logger.error(f'Health check failed: {e}', exc_info=True)
        raise
