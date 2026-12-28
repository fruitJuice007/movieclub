# === Stage 19: Общая сводка ===
# Project: MovieClub
from collections import Counter
from datetime import datetime


def summarize_films(films):
    counts = len(films)
    by_director = Counter(f["director"] for f in films)
    latest = sorted(films, key=lambda f: f["year"], reverse=True)[:5]
    return {"total": counts, "by_director": dict(by_director), "latest": latest}


def format_report(summary):
    lines = [f"Всего фильмов: {summary['total']}", "По режиссёрам:", ""]
    for director, count in sorted(summary["by_director"].items(),
                                  key=lambda x: x[1], reverse=True):
        lines.append(f"  {director}: {count}")
    lines.append("")
    lines.append("Самые свежие:")
    for film in summary["latest"]:
        lines.append(f"  {film['year']}: {film['title']} ({film['director']})")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"title": "Побег из Шоушенка", "director": "Фрэнк Дарабонт",
         "year": 1994, "genre": "драма"},
        {"title": "Начало", "director": "Кристофер Нолан",
         "year": 2010, "genre": "фантастика"},
        {"title": "Интерстеллар", "director": "Кристофер Нолан",
         "year": 2014, "genre": "фантастика"},
        {"title": "Список Шиндлера", "director": "Стивен Спилберг",
         "year": 1993, "genre": "драма"},
    ]
    print(format_report(summarize_films(sample)))
