from telebot.types import Message
from typing import List
from database.models import User, Search, Movie
from loader import bot
from keyboards.kb import (
    remove_reply_keyboard_markup,
    history_keyboard_markup,
)
from states.states import UserState as st


@bot.message_handler(commands=["history"])
def handle_history(message: Message):

    user_id = message.from_user.id
    user = User.get_or_none(User.user_id == user_id)
    if user is None:
        bot.reply_to(message, "Вы не зарегистрированы. Напишите /start")
        return
    else:
        bot.reply_to(
            message,
            "Введите:\n- 'фильмы' для показа последних 10 найденных фильмов\n- 'запросы' для показа последних 10 поисковых запросов\n- /cancel для отмены поиска",
            reply_markup=history_keyboard_markup(),
        )

    bot.set_state(message.from_user.id, st.history_search)


@bot.message_handler(state=st.history_search)
def handle_history_search(message: Message):

    user_id = message.from_user.id
    user = User.get_or_none(User.user_id == user_id)

    if message.text.lower() == "запросы":

        searches: List[Search] = user.searches.order_by(
            -Search.search_date, -Search.search_id
        ).limit(10)

        result = []
        result.extend(map(str, reversed(searches)))

        bot.send_message(
            message.from_user.id,
            "\n".join(result),
            reply_markup=remove_reply_keyboard_markup(),
        )

    elif message.text.lower() == "фильмы":
        searches: List[Movie] = user.movies.order_by(
            -Movie.search_date, -Movie.movie_id
        ).limit(10)

        result = []
        result.extend(map(str, reversed(searches)))

        for movie_result in result:
            bot.send_message(
                message.from_user.id,
                movie_result,
                reply_markup=remove_reply_keyboard_markup(),
            )

    else:
        bot.reply_to(
            message, "Вы ввели некорретный вариант. Введите 'фильмы' или 'запросы'"
        )
        return

    if not result:
        bot.send_message(
            message.from_user.id,
            "У вас еще нет истории поиска",
            reply_markup=remove_reply_keyboard_markup(),
        )
        return

    # bot.send_message(
    #     message.from_user.id,
    #     "\n".join(result),
    #     reply_markup=remove_reply_keyboard_markup(),
    # )
    bot.delete_state(message.from_user.id)
