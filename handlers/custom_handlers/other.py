from telebot.types import Message
from config_data.config import DEFAULT_COMMANDS
from loader import bot

valid_txt = ["привет"]
valid_cmd = ["/" + command for command, _ in DEFAULT_COMMANDS]
VALID_INPUT = valid_txt + valid_cmd

@bot.message_handler(state=None, func=lambda message: message.text.lower() == "привет")
def handle_hello(message: Message):
    bot.reply_to(message, f"Привет, {message.from_user.full_name}!")
    bot.delete_state(message.from_user.id)


@bot.message_handler(state=None, func=lambda message: message.text.lower() not in VALID_INPUT)
def handle_other(message: Message):
    text = "\n".join([f"/{command} - {description}" for command, description in DEFAULT_COMMANDS])
    bot.reply_to(message, f"Введена неизвестная команда, доступные варианты:\n{text}")
    bot.delete_state(message.from_user.id)
