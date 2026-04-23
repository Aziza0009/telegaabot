from aiogram.filters import BaseFilter
from aiogram.types import Message
from datetime import datetime

class ContainsKeywordFilter(BaseFilter):
    def __init__(self, keyword: str):
        self.keyword = keyword
    
    async def __call__(self, message:Message) -> bool:
        return self.keyword.lower() in message.text.lower()

    
class WorkTime(BaseFilter):
    async def __call__(self, message:Message):
        now_hour = datetime.now().hour
        return 9 <= now_hour < 18