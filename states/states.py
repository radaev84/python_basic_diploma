from telebot.handler_backends import State, StatesGroup


class UserState(StatesGroup):

    new_movie_search = State()
    filter_movie_genre = State()
    filter_movie_results_amount = State()
    history_search = State()
