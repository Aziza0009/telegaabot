from aiogram import Router

from routers.start import router as start_router
from routers.group_games import router as games_router

from routers.specials import router as special_router
from routers.handle_callback import router as callback_router
from routers.keywords import router as keywords_router
from routers.chat_member import router as chat_router
from routers.auth import router as auth_router
from middlewares.slowing import SlowMiddleware
from routers.orders import router as orders_router
from routers.movies import router as movies_router

router=Router()

games_router.message.middleware(SlowMiddleware(delay=2))
start_router.message.middleware(SlowMiddleware(delay=5))

router.include_routers(
    special_router,
    start_router,
    callback_router,
    keywords_router,
    games_router,
    chat_router,
    auth_router,
    orders_router,
    movies_router
)