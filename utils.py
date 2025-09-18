from telegram import Update
import os
import aiohttp
import uuid

TOKEN_WEATHER = os.getenv('TOKEN_WEATHER')
CAT_API = os.getenv('CAT_API')

def get_user_info(update: Update):
    chat_id = update.effective_chat.id
    user = update.effective_user
    timestamp = int(update.message.date.timestamp())
    first_name = user.first_name
    last_name = user.last_name if user.last_name else ""
    full_name = f"{first_name} {last_name}".strip()
    ava_str = f"{user.username}{timestamp}".strip()
    ava_url = f"https://robohash.org/{str(uuid.uuid4())}?set=set3"
    return chat_id, first_name, full_name, ava_url

async def generate_cat_image_url():
    URL = f"https://api.thecatapi.com/v1/images/search?breed_ids=beng&api_key={CAT_API}"  
    async with aiohttp.ClientSession() as session: 
        async with session.get(URL) as resp:  
            data = await resp.json() 
    return data[0]['url'] 

async def get_cat_facts(count: int = 3):
    try:
        URL = f"https://meowfacts.herokuapp.com/?lang=rus&count={count}"
        async with aiohttp.ClientSession() as session:
            async with session.get(URL) as resp:
                data = await resp.json()
    except aiohttp.ClientError:
        return f"Ошибка соединения"
    except:
        return f"Ошибка"
    return data.get("data", ["Факты о котах не найдены 😿"])

async def get_weather(lat: float, lon: float) -> str:
    url = f'https://api.openweathermap.org/data/2.5/weather?APPID={TOKEN_WEATHER}&lang=ru&units=metric&lat={lat}&lon={lon}'

    async with aiohttp.ClientSession() as session: 
        async with session.get(url) as resp:  
            resp.status  
            data = await resp.json()  

    city = data.get('name', 'Неизвестное место') 
    weather = data['weather'][0]['description']  
    temp = data['main']['temp'] 
    feels_like = data['main']['feels_like'] 
    wind_speed = data['wind']['speed']

    if wind_speed <= 5:
        wind_recom = "Погода хорошая, ветра почти нет"
    elif wind_speed <= 10:
        wind_recom = "Небольшой ветерок, ощущается чуть теплее"
    elif wind_speed <= 20:
        wind_recom = "Ветер сильный, одевайтесь теплее"
    elif wind_speed <= 30:
        wind_recom = "Ветер очень сильный, будьте осторожны, оставайтесь дома"
    else:
        wind_recom = "Ураганный ветер, никуда не выходите из дома!"

    # собираем ответ для пользователя
    report = (f"Сейчас в {city} (погода)\n"
              f"Температура: {temp}°C (ощущается как {feels_like}°C)\n"
              f"Ветер: {wind_speed} м/с\n"
              f"{wind_recom}")
    return report