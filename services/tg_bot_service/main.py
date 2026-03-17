import asyncio
import logging
import os
from urllib.parse import urlencode

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from services.tg_bot_service.config import BOT_TOKEN, FASTAPI_BASE_URL

# from dotenv import load_dotenv
from services.tg_bot_service.handlers import router

# load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()


async def main():
    """Основная точка входа в приложение бота"""

    logger.info('Starting bot...')
    dp.include_router(router)

    try:
        await bot.delete_webhook(drop_pending_updates=True)
        logger.info('Bot started successfully')
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f'Error occurred while running bot: {e}')
        raise
    finally:
        await bot.session.close()


if __name__ == '__main__':
    asyncio.run(main())
