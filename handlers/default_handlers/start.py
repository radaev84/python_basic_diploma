from telebot.types import Message
from peewee import IntegrityError
from database.models import User
from loader import bot
from keyboards.kb import commands_keyboard_markup
from loguru import logger


@bot.message_handler(commands=["start", "cancel"])
def handle_start(message: Message):

    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name
    last_name = message.from_user.last_name

    try:
        User.create(
            user_id=user_id,
            username=username,
            first_name=first_name,
            last_name=last_name,
        )
        bot.send_message(
            user_id,
            f"Добро пожаловать в поисковик фильмов, {first_name}!\nВыберите команду для продолжения",
            reply_markup=commands_keyboard_markup(),
        )
        logger.info(f"Новый пользователь: {first_name}, id: {user_id}")
    except IntegrityError:
        bot.send_message(
            user_id,
            f"Рад вас снова видеть, {first_name}!\nВыберите команду для продолжения",
            reply_markup=commands_keyboard_markup(),
        )
    finally:
        bot.delete_state(message.from_user.id)
