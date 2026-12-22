# === Stage 16: Статусы записей ===
# Project: MovieClub
from enum import Enum


class FilmStatus(Enum):
    """Статусы жизненного цикла фильма в Киноклубе."""
    NOT_RELEASED = "not_released"
    RELEASED = "released"
    WATCHED = "watched"
    DISLIKED = "disliked"
    ARCHIVED = "archived"


_TRANSITIONS = {
    FilmStatus.NOT_RELEASED: {
        FilmStatus.RELEASED,
    },
    FilmStatus.RELEASED: {
        FilmStatus.WATCHED,
        FilmStatus.ARCHIVED,
    },
    FilmStatus.WATCHED: {
        FilmStatus.DISLIKED,
        FilmStatus.ARCHIVED,
    },
    FilmStatus.DISLIKED: {
        FilmStatus.ARCHIVED,
    },
    FilmStatus.ARCHIVED: set(),
}


class Film:
    def __init__(self, title, director, year, genre):
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre
        self.status = FilmStatus.NOT_RELEASED

    def can_transition_to(self, new_status):
        return new_status in _TRANSITIONS.get(self.status, set())

    def transition_to(self, new_status):
        if not self.can_transition_to(new_status):
            raise ValueError(
                f"Недопустимый переход: {self.status.value} -> {new_status.value}"
            )
        self.status = new_status

    def __repr__(self):
        return (
            f"Film(title={self.title!r}, status={self.status.value})"
        )
