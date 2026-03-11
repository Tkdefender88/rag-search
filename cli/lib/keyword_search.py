
from .search_utils import DEFAULT_SEARCH_LIMIT, load_movies

def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[dict]:
    movies = load_movies()
    search_results = []

    for movie in movies:
        if query in movie['title']:
            search_results.append(movie)
        if len(search_results) == limit:
            break

    return search_results
