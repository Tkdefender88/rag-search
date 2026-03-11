
from .search_utils import DEFAULT_SEARCH_LIMIT, load_movies
import string

def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[dict]:
    movies = load_movies()
    search_results = []

    for movie in movies:
        processed_title = preprocess_text(movie['title'])
        processed_query = preprocess_text(query)
        if processed_query in processed_title:
            search_results.append(movie)
        if len(search_results) == limit:
            break

    return search_results


def preprocess_text(text: str) -> str:
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text
