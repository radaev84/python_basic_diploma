import requests


from config_data.config import API_KEY, API_BASE_URL
from datetime import date
from database.models import Movie

HEADERS = {"X-API-KEY": API_KEY, "Accept": "application/json"}


def get_movies_by_name(query: str, limit=5):
    api_full_url = f"{API_BASE_URL}/movie/search?page=1&limit={limit}&query={query}"
    response = requests.get(api_full_url, headers=HEADERS)
    return response


def parse_search(
    user_id: int,
    api_response: requests.Response,
    genres_filter=None,
    results_limit=1,
) -> list:
    results_parsed = []

    today = date.today()

    if genres_filter:
        genres_filter_list = [
            genre.lstrip().rstrip().lower() for genre in genres_filter.split(sep=",")
        ]

    response_dict = api_response.json()
    id = 0
    for result in response_dict.get("docs", {}):
        if len(results_parsed) < results_limit:

            name = str(result["name"])
            genres_list = [genre["name"] for genre in result["genres"]]
            genres = ", ".join(genres_list)
            year = str(result["year"])
            description = (
                result.get("description")
                if len(result.get("description", "")) > 0
                else " - "
            )
            rating_imdb = result["rating"]["imdb"]
            rating_imdb = (
                str(result["rating"]["imdb"])
                if result["rating"]["imdb"] is not None
                else " - "
            )
            age_rating = (
                str(result["ageRating"]) if result["ageRating"] is not None else " - "
            )
            countries = ", ".join([country["name"] for country in result["countries"]])
            poster = (
                str(result["poster"]["previewUrl"])
                if result["poster"]["previewUrl"] is not None
                else " - "
            )

            if not genres_filter or any(x in genres_list for x in genres_filter_list):
                id += 1
                result_parsed = f"{name} ({year}г., {countries})\nЖанр: {genres}\nОписание: {description}\nРейтинг(IMDB): {rating_imdb}\nВозрастной рейтинг: {age_rating}\nПостер: {poster}"

                movie_result = Movie(
                    user_id=user_id,
                    name=name,
                    year=year,
                    countries=countries,
                    genres=genres,
                    description=description,
                    rating_imdb=rating_imdb,
                    age_rating=age_rating,
                    poster=poster,
                    search_date=today,
                )
                movie_result.save()

                results_parsed.append(f"{id}. {result_parsed}")

    return results_parsed
