# === Stage 9: Поиск по нескольким словам ===
# Project: MovieClub
def parse_search_query(query):
    query = query.strip().lower()
    if not query:
        return None, None, None
    tokens = query.split()
    includes = []
    excludes = []
    for token in tokens:
        if token.startswith('-'):
            excludes.append(token[1:].strip())
        else:
            includes.append(token)
    if not includes and not excludes:
        return None, None, None
    return includes, excludes, False


def search_movies(movies, query):
    includes, excludes, _ = parse_search_query(query)
    if includes is None and excludes is None:
        return movies
    results = []
    for movie in movies:
        name = movie.get('name', '').lower()
        director = movie.get('director', '').lower()
        genre = movie.get('genre', '').lower()
        year = movie.get('year', '')
        text = ' '.join([name, director, genre, str(year)])
        if includes:
            if not any(word in text for word in includes):
                continue
        if excludes:
            if any(word in text for word in excludes):
                continue
        results.append(movie)
    return results


class Movie:
    def __init__(self, name, director, year, genre):
        self.name = name
        self.director = director
        self.year = year
        self.genre = genre

    def to_dict(self):
        return {'name': self.name, 'director': self.director, 'year': self.year, 'genre': self.genre}


def search_movies_objects(movies, query):
    includes, excludes, _ = parse_search_query(query)
    if includes is None and excludes is None:
        return movies
    results = []
    for movie in movies:
        name = movie.name.lower()
        director = movie.director.lower()
        genre = movie.genre.lower()
        year = str(movie.year)
        text = ' '.join([name, director, genre, year])
        if includes:
            if not any(word in text for word in includes):
                continue
        if excludes:
            if any(word in text for word in excludes):
                continue
        results.append(movie)
    return results
