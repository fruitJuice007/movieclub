# === Stage 18: Просмотр истории ===
# Project: MovieClub
def make_compact_watch(watch: dict) -> str:
    """Формирует компактное представление одной записи «просмотр».

    watch — словарь с полями watch_id, movie (словарь фильма),
    user (строка или None), rating (int или None), watched_at (строка или None).
    Возвращает строку в едином компактном формате.
    """
    title = watch.get("movie", {}).get("title", "")
    user = watch.get("user")
    rating = watch.get("rating")
    watched_at = watch.get("watched_at")

    if not title:
        title = "(без названия)"
    if not user:
        user = "аноним"
    if rating is None:
        rating = "—"
    if not watched_at:
        watched_at = "—"

    return f"{title} [{user}] оценка={rating} дата={watched_at}"


def split_compact_watch(line: str) -> dict:
    """Разбирает строку компактного просмотра обратно в словарь.

    Ожидается формат, созданный make_compact_watch. Если строка пустая,
    возвращается пустой словарь.
    """
    if not line:
        return {}

    title, rest = _split_title(line)
    user, rest = _split_field(rest, "пользователь", user)
    rating, rest = _split_field(rest, "оценка", rating)
    watched_at = rest.strip()

    movie = {"title": title}
    return {"movie": movie, "user": user, "rating": rating, "watched_at": watched_at}


def _split_title(line: str):
    """Отделяет название фильма (до первого [) от остальной строки."""
    if "[" not in line:
        return line.strip(), ""
    title, rest = line.split("[", 1)
    title = title.strip()
    return title, rest.strip()


def _split_field(rest: str, prefix: str, value):
    """Ищет в строке пометку prefix и извлекает значение после неё."""
    if prefix in rest:
        _, value_str = rest.split(prefix, 1)
        value = value_str.strip()
    return value, rest
