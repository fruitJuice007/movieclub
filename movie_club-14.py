# === Stage 14: Поиск дубликатов ===
# Project: MovieClub
def normalize_title(title: str) -> str:
    return re.sub(r"\s+", " ", title.strip().lower())


def normalize_director(director: str) -> str:
    return re.sub(r"\s+", " ", director.strip().lower())


def normalize_year(year) -> str:
    if year is None:
        return ""
    return str(int(year))


def normalize_genre(genre: str) -> str:
    return re.sub(r"\s+", " ", genre.strip().lower())


def normalize_film(film: dict) -> tuple:
    return (
        normalize_title(getattr(film, "title", film.get("название", ""))),
        normalize_director(getattr(film, "director", film.get("режиссёр", ""))),
        normalize_year(getattr(film, "year", film.get("год", None))),
        normalize_genre(getattr(film, "genre", film.get("жанр", ""))),
    )


def signature(film: dict) -> tuple:
    return normalize_film(film)


def find_duplicates(films) -> list:
    seen = {}
    for film in films:
        key = signature(film)
        if key in seen:
            seen[key].append(film)
        else:
            seen[key] = [film]
    return [group for group in seen.values() if len(group) > 1]


def find_duplicates_by_field(films, field) -> list:
    groups = {}
    for film in films:
        value = getattr(film, field, film.get(field, ""))
        normalized = normalize_director(value) if field != "год" else normalize_year(value)
        if normalized in groups:
            groups[normalized].append(film)
        else:
            groups[normalized] = [film]
    return [group for group in groups.values() if len(group) > 1]
