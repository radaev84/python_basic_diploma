from peewee import (
    AutoField,
    CharField,
    DateField,
    ForeignKeyField,
    IntegerField,
    Model,
    SqliteDatabase,
)

from config_data import config

db = SqliteDatabase(config.DB_PATH)


class BaseModel(Model):
    class Meta:
        database = db


class User(BaseModel):
    user_id = IntegerField(primary_key=True)
    username = CharField()
    first_name = CharField()
    last_name = CharField(null=True)


class Search(BaseModel):

    search_id = AutoField()
    user_id = ForeignKeyField(User, backref="searches")
    query = CharField()
    search_date = DateField()

    def __str__(self):
        return "{search_date}: {query}".format(
            query=self.query,
            search_date=self.search_date.strftime(config.DATE_FORMAT),
        )


class Movie(BaseModel):

    movie_id = AutoField()
    user_id = ForeignKeyField(User, backref="movies")
    name = CharField()
    year = CharField()
    countries = CharField()
    genres = CharField()
    description = CharField()
    rating_imdb = CharField()
    age_rating = CharField()
    poster = CharField()
    search_date = DateField()

    def __str__(self):
        return "Дата поиска: {search_date}\n{name} ({year}г., {countries})\nЖанр: {genres}\nОписание: {description}\nРейтинг(IMDB): {rating_imdb}\nВозрастной рейтинг: {age_rating}\nПостер: {poster}".format(
            name=self.name,
            year=self.year,
            countries=self.countries,
            genres=self.genres,
            description=self.description,
            rating_imdb=self.rating_imdb,
            age_rating=self.age_rating,
            poster=self.poster,
            search_date=self.search_date.strftime(config.DATE_FORMAT),
        )


def create_models():
    db.create_tables(BaseModel.__subclasses__())
