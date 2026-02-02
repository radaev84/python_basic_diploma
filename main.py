from loader import bot
import handlers.custom_handlers  # noqa
import handlers.default_handlers  # noqa
from database.models import create_models
from telebot.custom_filters import StateFilter
from utils.set_bot_commands import set_default_commands

from loguru import logger


if __name__ == "__main__":
    logger.add(
        "logs/info.log",
        rotation="500 MB",
        format="{time} {level} {message}",
        level="INFO",
    )

    create_models()
    bot.add_custom_filter(StateFilter(bot))
    set_default_commands(bot)
    logger.info("Бот запущен")
    try:
        bot.infinity_polling()
    except Exception as e:
        logger.error("Ошибка: {e}")
    finally:
        logger.info("Бот остановлен")
