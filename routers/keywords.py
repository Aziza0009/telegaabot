from random import randint
from aiogram import Router, F

from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton
from aiogram.filters.command import Command
from aiogram.filters import BaseFilter
from filters.keywords_filter import ContainsKeywordFilter, WorkTime

from datetime import datetime

router = Router()


@router.message(ContainsKeywordFilter(keyword='python'), WorkTime())
async def keyword_contains_handle(message:Message):
    await message.answer('Пайтон в рабочее время')

@router.message(ContainsKeywordFilter(keyword='python'))
async def keyword_contains_handler(message:Message):
    await message.answer('Пайтон в нерабочее время')