from aiogram.fsm.state import StatesGroup, State


class AddMovie(StatesGroup):
    title = State()
    year = State()
    genre = State()
    rating = State()
    poster_url = State()