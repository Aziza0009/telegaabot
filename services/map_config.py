
class MapConfig:
    WEATHER_KEY= 'f3f38e96-17f2-4845-b85f-4e405a81df84'
    GEO_KEY = '1342ae3b-01c5-4b59-b969-b437390676c4'
    headers = {'X-Yandex-API-Key': WEATHER_KEY}
    weather_url = 'https://api.weather.yandex.ru/v2/forecast'
    geocode_url = f'https://geocode-maps.yandex.ru/1.x/?apikey={GEO_KEY}'

map_config = MapConfig()