from telebot.types import Message

from config_data.config import DEFAULT_COMMANDS
from loader import bot


@bot.message_handler(commands=["help"])
def handle_help(message: Message):
    text = "\n".join([f"/{command} - {description}" for command, description in DEFAULT_COMMANDS])
    bot.reply_to(message, f"Доступные команды:\n{text}")
    bot.delete_state(message.from_user.id)
