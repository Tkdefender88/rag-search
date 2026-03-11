
from .search_utils import DEFAULT_SEARCH_LIMIT, load_movies, load_stopwords
from nltk.stem import PorterStemmer
import string

def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[dict]:
    movies = load_movies()
    search_results = []

    for movie in movies:
        title_tokens = tokenize(movie['title'])
        query_tokens = tokenize(query)
        if token_match(query_tokens, title_tokens):
            search_results.append(movie)
        if len(search_results) == limit:
            break

    return search_results


def token_match(query_tokens: list[str], title_tokens: list[str]) -> bool:
    for qtok in query_tokens:
        for ttok in title_tokens:
            if qtok in ttok:
                return True
    return False


def tokenize(text: str) -> list[str]:
    text = preprocess_text(text)
    stop_words = load_stopwords()
    stemmer = PorterStemmer()
    tokens = filter(lambda s: s != '', text.split())
    tokens = filter(lambda t: t.lower() not in stop_words, tokens)
    tokens = map(lambda t: stemmer.stem(t), tokens)
    return tokens


def preprocess_text(text: str) -> str:
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text
