from random import choice

from aiogram import Router, F

from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from aiogram.types import Message, KeyboardButton, InlineKeyboardButton, PhotoSize
from aiogram.filters.command import Command


router = Router()


@router.message(Command('special_buttons'))
async def special_buttons(message: Message):
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text='Запросить локацию', request_location=True),
        KeyboardButton(text='Запросить контакт', request_contact=True)
    )
    await message.answer('Введите действие', reply_markup=builder.as_markup(resize_keyboard=True))


@router.message(Command('profile_links'))
async def profile_links(message:Message):
    builder = InlineKeyboardBuilder()

    builder.row(
        InlineKeyboardButton(text='Ссылка на GitHub:', url='https://github.com/'))
    builder.row(
        InlineKeyboardButton(text='Ссылка на Youtube:', url='https://youtube.com/'))
    await message.answer('Выберите ссылку:', reply_markup=builder.as_markup())


@router.message(Command('motivation'))
async def get_motivation(message:Message):
    text = [
        'Ты хорош',
        'Ты хороший друг',
        'Ты ок'
    ]
    access_users = (8489239670, )
    if message.from_user.id in access_users: # type: ignore
        await message.answer(choice(text))
    else:
        await message.answer('Тебе не отвечу')

@router.message(F.photo)
async def ger_photo_handke(message: Message):
    await message.answer('Это фото')