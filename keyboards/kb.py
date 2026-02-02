from telebot.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove


def skip_reply_keyboard_markup():

    button_no = KeyboardButton(text="Нет")

    skip_reply_keyboard = ReplyKeyboardMarkup()
    skip_reply_keyboard.add(button_no)
    return skip_reply_keyboard


def history_keyboard_markup():

    button_seraches = KeyboardButton(text="Запросы")
    button_movies = KeyboardButton(text="Фильмы")

    history_keyboard = ReplyKeyboardMarkup()
    history_keyboard.add(button_seraches, button_movies)
    return history_keyboard


def commands_keyboard_markup():

    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton(text="/search"), KeyboardButton(text="/history"))
    return markup


def remove_reply_keyboard_markup():
    return ReplyKeyboardRemove()
