"""Точка входа для сервиса недвижимости"""

import asyncio
import logging
import os

import uvicorn
from dotenv import load_dotenv

from services.mock_realty_service.app import create_app

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)

app = create_app()


async def main():
    """Основная точка входа в приложение"""
    host = os.getenv('HOST', '0.0.0.0')
    port = int(os.getenv('PORT', '8000'))

    logger.info(f'🚀 Запуск Mock Realty Service на {host}:{port}')

    config = uvicorn.Config(
        app, host=host, port=port, log_level='info', reload=os.getenv('DEBUG', 'False').lower() == 'true'
    )

    server = uvicorn.Server(config)
    await server.serve()


if __name__ == '__main__':
    asyncio.run(main())
