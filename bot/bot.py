import asyncio
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from bot.config import BOT_TOKEN, APP_NAME
from bot.handlers.start import router as start_router

from aiogram import Bot, Dispatcher

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
dp.include_router(start_router)

async def main():
    logger.info(f"🚀 {APP_NAME} запущен и готов к 5 тестерам")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())