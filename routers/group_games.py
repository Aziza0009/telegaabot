from aiogram import Router
from aiogram.enums.dice_emoji import DiceEmoji

from aiogram.types import Message
from aiogram.filters.command import Command

from filters.chat_type import ChatTypeFilter

router = Router()

@router.message(ChatTypeFilter(chat_type=['group', 'supergroup']), 
                Command('dice'))
async def dice_in_group_handle(message:Message):
    await message.answer_dice(emoji=DiceEmoji.DICE)



@router.message(ChatTypeFilter(chat_type=['group', 'supergroup']), 
                Command('basketball'))
async def basketball_in_group_handle(message:Message):
    await message.answer_dice(emoji=DiceEmoji.BASKETBALL) 