from telegram.ext import ApplicationBuilder, MessageHandler, filters, CommandHandler, ContextTypes
import os
from dotenv import load_dotenv
from handlers import wake_up, get_id, handle_location, handle_messages


def run_bot():
    load_dotenv()

    TOKEN = os.getenv('TOKEN')

    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", wake_up))
    application.add_handler(CommandHandler("get_id", get_id))
    application.add_handler(MessageHandler(filters.LOCATION, handle_location)) 
    application.add_handler(MessageHandler(filters.TEXT, handle_messages))  
    application.run_polling(poll_interval=1.0)