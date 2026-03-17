"""Создание и настройка FastAPI приложения"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from services.mock_realty_service.routers import apartments_router, healthcheck_router

logger = logging.getLogger(__name__)


# Lifespan - то, что выполняется один раз при запуске сервиса и один раз после завершения
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan менеджер для приложения"""

    # Здесь можно выполнить:
    # Подключение к базе
    # Инициализация кэша
    # Настройки фоновых задач
    # Создание пулов соединений
    logger.info('🚀 Запуск приложения недвижимости')

    yield

    # Используется для:
    # Корректного закрытия соединений с базой
    # Очистки кэша
    # Сохранения состояния
    # Отправки метрик
    logger.info('🛑 Остановка приложения недвижимости')


def create_app() -> FastAPI:
    """Создает и настраивает FastAPI приложение"""

    app = FastAPI(
        title='Mock Realty Service API',
        description='API для мок-сервиса недвижимости',
        version='0.2.0',
        lifespan=lifespan,
        docs_url='/docs',
        redoc_url='/redoc',
    )

    # Настройка CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=['*'],
        allow_credentials=True,
        allow_methods=['*'],
        allow_headers=['*'],
    )

    # Подключение роутеров
    app.include_router(apartments_router)
    app.include_router(healthcheck_router)

    return app
