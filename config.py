import os

from dotenv import load_dotenv

load_dotenv()


class BotSettings:
    TOKEN: str = '8724066196:AAFrY3984pd7MAc_PTxwt609c1Xo6H1A96w'
    PAMENT_TOKEN: str = '1744374395:TEST:d13076c913710fa1c632'


bot_settings = BotSettings()

#bot > адрес > координаты > api погоды > json(['fact']['temp']) > bot

class MapConfig:
    API_KEY = 'f3f38e96-17f2-4845-b85f-4e405a81df84'
    headers = {'X-Yandex-Weather-Key': API_KEY}
    weather_url = 'https://api.weather.yandex.ru/v2/forecast?'
    geocode_url = 'https://geocoder-maps.yandex.ru/1.x/?apikey'

map_config = MapConfig()
