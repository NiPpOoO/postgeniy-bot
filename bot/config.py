from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
APP_NAME = "ПостГений"
MAX_FREE_GENERATIONS = 5

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в .env")