from aiogram import Bot, Dispatcher

import asyncio
import logging

from routers import router as main_router
from middlewares.logging import LoggingMiddleware

from config import bot_settings
from db import init_db


async def main():

    logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )
    bot = Bot(token=bot_settings.TOKEN) # type: ignore
    dp = Dispatcher()
    await init_db()

    
    dp.include_router(main_router)
    dp.update.middleware(LoggingMiddleware())
    await bot.delete_webhook(drop_pending_updates=True) 
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())