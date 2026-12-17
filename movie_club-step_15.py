# === Stage 15: Избранное ===
# Project: MovieClub
from __future__ import annotations


class Movie:
    def __init__(self, title, director, year, genre):
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre
        self.favorited = False

    def favorite(self):
        if not self.favorited:
            self.favorited = True
            print(f"«{self.title}» добавлено в избранное")
        else:
            print(f"«{self.title}» уже в избранном")

    def unfavorite(self):
        if self.favorited:
            self.favorited = False
            print(f"«{self.title}» убрано из избранного")
        else:
            print(f"«{self.title}» не было в избранном")

    def is_favorited(self):
        return self.favorited

    def __repr__(self):
        return f"Movie(title={self.title!r}, director={self.director!r}, year={self.year}, genre={self.genre!r})"
