from telebot.types import Message
from loader import bot
from api.poiskkino import get_movies_by_name, parse_search
from keyboards.kb import (
    remove_reply_keyboard_markup,
    skip_reply_keyboard_markup,
)
from states.states import UserState as st
from database.models import Search, User
from datetime import date
from loguru import logger

DEFAULT_RESULTS_LIMIT = 5


@bot.message_handler(commands=["search"])
def handle_new_movie_search(message: Message) -> None:
    user_id = message.from_user.id
    user = User.get_or_none(User.user_id == user_id)
    if user is None:
        bot.reply_to(message, "Вы не зарегистрированы. Напишите /start")
        return

    bot.send_message(
        message.from_user.id,
        "Введите название фильма\n" \
        "или /cancel для отмены поиска",
        reply_markup=remove_reply_keyboard_markup(),
    )
    bot.set_state(message.from_user.id, st.new_movie_search)
    with bot.retrieve_data(message.from_user.id) as data:
        data["new_search"] = {"user_id": message.from_user.id}


@bot.message_handler(state=st.new_movie_search)
def handle_new_movie_title(message: Message) -> None:
    with bot.retrieve_data(message.from_user.id) as data:
        data["new_search"]["title"] = message.text

    bot.send_message(
        message.from_user.id,
        "Ограничить поиск по жанру?\nПеречислите варианты через запятую и без пробелов или введите 'нет' для продолжения",
        reply_markup=skip_reply_keyboard_markup(),
    )
    bot.set_state(message.from_user.id, st.filter_movie_genre)


@bot.message_handler(
    state=st.filter_movie_genre,
)
def handle_filter_movie_genre_result(message: Message) -> None:

    if message.text.lower() == "нет":
        genres = None
    else:
        genres = message.text

    with bot.retrieve_data(message.from_user.id) as data:
        data["new_search"]["genres"] = genres

    bot.send_message(
        message.from_user.id,
        "Изменить количество выводимых результатов? (5 по умолчанию)\nВведите число от 1 до 10 или отправьте 'нет' для продолжения",
        reply_markup=skip_reply_keyboard_markup(),
    )
    bot.set_state(message.from_user.id, st.filter_movie_results_amount)


@bot.message_handler(
    state=st.filter_movie_results_amount,
)
def filter_movie_results_amount_result(message: Message) -> None:

    if message.text.lower() == "нет":
        limit = DEFAULT_RESULTS_LIMIT

    else:

        if not message.text.isdigit():

            bot.send_message(
                message.chat.id,
                "Введите число от 1 до 10, попробуй ещё раз!",
                reply_markup=remove_reply_keyboard_markup(),
            )
            return

        if int(message.text) < 1 or int(message.text) > 10:
            bot.send_message(
                message.chat.id,
                "Введите число от 1 до 10, попробуй ещё раз!",
                reply_markup=remove_reply_keyboard_markup(),
            )
            return
        else:
            limit = int(message.text)

    with bot.retrieve_data(message.from_user.id) as data:
        title = data["new_search"]["title"]
        genres = data["new_search"]["genres"]

    if genres:
        bot.send_message(
            message.from_user.id,
            f"Ищу по названию - '{title}' в жанрах: {genres}",
            reply_markup=remove_reply_keyboard_markup(),
        )
    else:
        bot.send_message(
            message.from_user.id,
            f"Ищу по названию - '{title}'",
            reply_markup=remove_reply_keyboard_markup(),
        )
    today = date.today()
    new_search = Search(
        user_id=data["new_search"]["user_id"],
        query=f"/search {title} - {genres} - {limit}",
        search_date=today,
    )
    new_search.save()
    try:
        search_result = get_movies_by_name(query=title, limit=100)
        if search_result and search_result.status_code == 200:
            parsed_results = parse_search(
                user_id=message.from_user.id,
                api_response=search_result,
                genres_filter=genres,
                results_limit=limit,
            )
            if parsed_results:
                for result in parsed_results:
                    bot.send_message(message.from_user.id, result)
            else:
                bot.send_message(message.from_user.id, f"К сожалению ничего не найдено")

        else:
            bot.send_message(
                message.from_user.id,
                f"Не удалось получить ответ от API ПоискКино, попробуйте повторить запрос позднее",
            )

            logger.error(
                f"Ошибка {search_result.status_code} при доступе к API: {search_result.reason}"
            )

    except Exception as e:
        bot.send_message(
            message.from_user.id,
            f"Не удалось сделать запрос к сервису API ПоискКино, попробуйте повторить запрос позднее",
        )
        logger.error(f"Не удалось получить доступ к API: {e}")

    bot.delete_state(message.from_user.id)
