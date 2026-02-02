import os
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()

API_KEY = os.getenv("API_KEY")
API_BASE_URL = "https://api.poiskkino.dev/v1.4"
BOT_TOKEN = os.getenv("BOT_TOKEN")
DB_PATH = "database/database.db"
DATE_FORMAT = "%d.%m.%Y"
DEFAULT_COMMANDS = (
    ("start", "Запустить бота"),
    ("help", "Вывести справку"),
    ("search", "Поиск фильма по названию"),
    ("history", "История запросов поиска"),
)
