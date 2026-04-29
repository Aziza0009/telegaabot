import aiohttp
import asyncio
import certifi
import ssl
from .map_config import map_config


async def get_coord(city: str):
    ssl_context = ssl.create_default_context(cafile=certifi.where())

    async with aiohttp.ClientSession() as session:
        params = {'geocode': city, 'format': 'json'}

        async with session.get(map_config.geocode_url, params=params, ssl=ssl_context) as resp:
            resp_json = await resp.json()
            try:
                feature = resp_json['response']['GeoObjectCollection']['featureMember']
                pos = feature[0]['GeoObject']['Point']['pos']
                lon, lat = pos.split()
                return lat, lon
            except (IndexError, KeyError):
                return None, None


async def get_weather_to_day(city: str):
    lat, lon = await get_coord(city=city)
    print(lat, lon)
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    async with aiohttp.ClientSession() as session:
        params = {'lat': lat, 'lon': lon}
        async with session.get(map_config.weather_url, params=params, headers=map_config.headers, ssl=ssl_context) as resp:
            resp_json = await resp.json()
            fact = resp_json['fact']

            daytime = {'n':'ночь', 'e':'вечер', 'd':'день', 'm':'утро'}
            seasons = {'summer':'лето', 'autumn': 'осень', 'winter':'зима', 'spring': 'весна'}
            daytime_raw = fact.get('daytime')
            daytime = daytime.get(daytime_raw, daytime_raw)

            season_raw = fact.get('season')
            season = seasons.get(season_raw, season_raw)

            weather_data = {
                'daytime': daytime,
                'season': season,
                'feels_like': f'Ощущается как {fact.get('feels_like')}°C',
                'temp': f'Температура {fact.get('temp')}°C'
            }
            return weather_data
        
