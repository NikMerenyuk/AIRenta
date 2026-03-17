"""Клиент для взаимодействия с API недвижимости"""

import asyncio
import logging
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import aiohttp

from services.tg_bot_service.config import FASTAPI_BASE_URL

logger = logging.getLogger(__name__)


class RealtyApiClient:
    """Клиент для взаимодействия с API недвижимости"""

    def __init__(self, base_url: str = FASTAPI_BASE_URL):
        self.base_url = base_url.rstrip('/')

    async def search_apartments(self, params: Dict[str, Any]) -> Optional[list]:
        """
        Получает список квартир по заданным параметрам
        :param params: Параметры поиска
        :return: Список квартир или None в случае ошибки
        """
        url = f'{self.base_url}/apartments/'
        full_url = f'{url}?{urlencode(params)}' if params else url

        try:
            timeout = aiohttp.ClientTimeout(total=30)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(full_url) as response:
                    if response.status == 200:
                        data = await response.json()
                        logger.info(f'Получено {len(data)} квартир по параметрам {params}')
                        return data
                    else:
                        logger.error(f'Ошибка API: {response.status}, URL: {full_url}')
                        return []
        except asyncio.TimeoutError:
            logger.error(f'Таймаут при запросе к API: {full_url}')
            return None
        except aiohttp.ClientError as e:
            logger.error(f'Ошибка HTTP-клиента: {e}, URL: {full_url}')
            return None
        except Exception as e:
            logger.error(f'Неизвестная ошибка при запросе API: {e}, URL: {full_url}')
            return None


realty_api_client = RealtyApiClient()
