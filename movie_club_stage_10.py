# === Stage 10: Теги ===
# Project: MovieClub
from typing import Dict, List, Optional


class Tag:
    def __init__(self, name: str) -> None:
        self.name = name

    def __repr__(self) -> str:
        return f"Tag({self.name!r})"

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Tag) and other.name == self.name

    def __hash__(self) -> int:
        return hash(self.name)


class MovieTags:
    def __init__(self) -> None:
        self._tags: Dict[str, set] = {}

    def add(self, movie_title: str, tag_name: str) -> None:
        self._tags.setdefault(movie_title, set()).add(tag_name)

    def remove(self, movie_title: str, tag_name: str) -> bool:
        movies = self._tags.get(movie_title)
        if movies is None:
            return False
        return movies.discard(tag_name)

    def search(self, tag_name: str) -> List[str]:
        return sorted(movie for movie, tags in self._tags.items() if tag_name in tags)

    def __repr__(self) -> str:
        return f"MovieTags({self._tags!r})"


def create_tag(name: str) -> Tag:
    return Tag(name)
