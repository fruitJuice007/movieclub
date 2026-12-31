# === Stage 20: Недельный отчёт ===
# Project: MovieClub
def generate_weekly_report(films, screenings):
    """
    Недельный отчёт: фильмы с количеством просмотров и средней оценкой.

    films: список словарей вида {"title": str, "director": str,
        "year": int, "genre": str}
    screenings: список словарей вида {"film": str, "rating": float}
    """
    from collections import defaultdict

    watch_counts = defaultdict(int)
    rating_sums = defaultdict(float)

    for screening in screenings:
        film_title = screening["film"]
        watch_counts[film_title] += 1
        if "rating" in screening:
            rating_sums[film_title] += screening["rating"]

    rows = []
    rows.append(f"{'#':<4} {'Название':<25} {'Режиссёр':<20} {'Год':<6} "
                f"{'Просмотров':<10} {'Средняя оценка':<14}")
    rows.append("-" * 95)

    for index, film in enumerate(films, start=1):
        title = film["title"]
        director = film["director"]
        year = film["year"]
        genre = film["genre"]

        count = watch_counts.get(title, 0)
        if count > 0:
            average = rating_sums.get(title, 0.0) / count
            rating_str = f"{average:.2f}"
        else:
            rating_str = "-"

        rows.append(f"{index:<4} {title:<25} {director:<20} {year:<6} "
                    f"{count:<10} {rating_str:<14}")

    return "\n".join(rows)


if __name__ == "__main__":
    sample_films = [
        {"title": "Интерстеллар", "director": "Ной Уизерс", "year": 2014, "genre": "Фантастика"},
        {"title": "Джон Уик", "director": "Чад Стахелски", "year": 2014, "genre": "Боевик"},
        {"title": "Паразиты", "director": "Пон Джун-хо", "year": 2019, "genre": "Драма"},
    ]

    sample_screenings = [
        {"film": "Интерстеллар", "rating": 9.0},
        {"film": "Интерстеллар", "rating": 8.5},
        {"film": "Джон Уик", "rating": 8.0},
        {"film": "Джон Уик", "rating": 7.5},
        {"film": "Паразиты", "rating": 9.5},
    ]

    print(generate_weekly_report(sample_films, sample_screenings))
