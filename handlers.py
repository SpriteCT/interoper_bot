from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import  ContextTypes
from utils import get_cat_facts, get_user_info, generate_cat_image_url, get_weather

async def handle_messages(update, context):
    chat = update.effective_chat.id
    text = update.message.text.lower()
    if text == "мой id":
        await get_id(update, context)
    elif text == "сгенери аватар":
        await send_ava(update, context)
    elif text == "проснись!":
        await wake_up(update, context)
    elif text == "погода сейчас":
        await request_location(update, context)
    elif text == "сгенерируй котика":
        await send_cat(update, context)
    elif text == "факты о котах":
        await send_cat_fact(update, context)

async def wake_up(update, context):
    button = ReplyKeyboardMarkup([['Погода сейчас', 'Сгенери аватар'],
        ['Факты о котах', 'Мой id'],
        ['Сгенерируй котика']], resize_keyboard=True)
    chat = update.effective_chat.id
    await context.bot.send_message(chat_id=chat, text="Я проснулся!", reply_markup=button)

async def get_id(update, context):
    chat = update.effective_chat.id 
    await context.bot.send_message(chat_id=chat, text=f"Твой чат ID: {get_user_info(update)[0]}")

async def send_ava(update, context):
    chat = update.effective_chat.id 
    await context.bot.send_photo(chat_id=chat, photo=get_user_info(update)[3], caption=f"Твой аватар, {get_user_info(update)[1]}")

async def send_cat(update, context):
    chat = update.effective_chat.id 
    cat_url = await generate_cat_image_url()  # ждём результат
    await context.bot.send_photo(chat_id=chat, photo=cat_url, caption="Вот твой котик!")


async def send_cat_fact(update, context):
    chat = update.effective_chat.id
    facts = await get_cat_facts(3) 
    if  "Ошибка" in facts:
        message = facts
    else:
        message = "🐱 Факты о котиках:\n\n" + "\n\n".join([f"✨ {fact}" for fact in facts])
    await context.bot.send_message(chat_id=chat, text=message)

async def request_location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_info = get_user_info(update)
    location_keyboard = ReplyKeyboardMarkup(
        [[KeyboardButton('📍 Отправить координаты', request_location=True)]],
        resize_keyboard=True, 
        one_time_keyboard=True
    )
    await context.bot.send_message(chat_id=user_info[0], text="Пожалуйста, поделитесь своей геолокацией",
                                   reply_markup=location_keyboard)

async def handle_location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        location = update.message.location
        if location:
            latitude = location.latitude
            longitude = location.longitude
        else:
            # если геолокация не пришла – по умолчанию Москва
            latitude = 55.7522
            longitude = 37.6156
        context.user_data['location'] = (latitude, longitude)

        weather_report = await get_weather(latitude, longitude)
        await update.message.reply_text(weather_report)

    except Exception as e:
        await update.message.reply_text('Ошибка при обработке геолокации.')

    weather_report = await get_weather(latitude, longitude)
    await update.message.reply_text(weather_report)

    main_menu = ReplyKeyboardMarkup([['Погода сейчас', 'Сгенери аватар'],
        ['Факты о котах', 'Мой id'],
        ['Сгенерируй котика']], resize_keyboard=True)

    await update.message.reply_text('↩', reply_markup=main_menu) 

