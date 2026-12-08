# === Stage 11: Группировка ===
# Project: MovieClub
from collections import Counter


def count_by_director(films):
    grouped = Counter(f["director"] for f in films)
    return dict(sorted(grouped.items()))


def group_by_director(films):
    result = {}
    for film in films:
        result.setdefault(film["director"], []).append(film)
    return result


def summarize(films):
    directors = count_by_director(films)
    lines = ["Просмотры по режиссёру:"]
    for director, count in directors.items():
        lines.append(f"  {director}: {count}")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"title": "Interstellar", "director": "Nolan", "year": 2014, "genre": "Sci-Fi"},
        {"title": "Dunkirk", "director": "Nolan", "year": 2017, "genre": "War"},
        {"title": "The Dark Knight", "director": "Nolan", "year": 2008, "genre": "Action"},
        {"title": "Pulp Fiction", "director": "Tarantino", "year": 1994, "genre": "Crime"},
        {"title": "Parasite", "director": "Bong", "year": 2019, "genre": "Thriller"},
    ]
    print(summarize(sample))
