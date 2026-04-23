from collections.abc import Awaitable, Callable
from typing import Any, Callable

from aiogram import BaseMiddleware

from aiogram.types import TelegramObject, Update

class LoggingMiddleware(BaseMiddleware):
    async def __call__(self, handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]], event: TelegramObject, data: dict[str, Any]) -> Any:
        print(f'Processing update: {event}')
        return await handler(event, data)