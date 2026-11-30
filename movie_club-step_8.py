# === Stage 8: Сортировка записей ===
# Project: MovieClub
from datetime import datetime


def sort_by_title(records, order="asc"):
    """Сортирует список фильмов по названию, по возрастанию или убыванию."""
    return sorted(
        records,
        key=lambda record: record["title"].lower(),
        reverse=(order == "desc"),
    )


def sort_by_created_at(records, order="asc"):
    """Сортирует список фильмов по дате создания, по возрастанию или убыванию."""
    return sorted(
        records,
        key=lambda record: record["created_at"],
        reverse=(order == "desc"),
    )


def sort_records(records, field, order="asc"):
    """Гибкая сортировка записей по указанному полю с учётом направления."""
    if field == "title":
        return sort_by_title(records, order)
    if field == "created_at":
        return sort_by_created_at(records, order)
    raise ValueError("Неподдерживаемое поле для сортировки: " + field)


def sort_records_by_multiple(records, fields, order="asc"):
    """Сортировка по нескольким полям: сначала по названию, затем по дате создания."""
    return sorted(
        records,
        key=lambda record: (
            record["title"].lower(),
            record["created_at"],
        ),
        reverse=(order == "desc"),
    )


if __name__ == "__main__":
    sample = [
        {"title": "Побег из Шоушенка", "created_at": datetime(2023, 1, 15)},
        {"title": "Криминальное чтиво", "created_at": datetime(2022, 6, 1)},
        {"title": "Начало", "created_at": datetime(2023, 3, 20)},
    ]

    print("По названию (asc):")
    for film in sort_records(sample, "title", "asc"):
        print(film["title"])

    print("\nПо названию (desc):")
    for film in sort_records(sample, "title", "desc"):
        print(film["title"])

    print("\nПо дате создания (asc):")
    for film in sort_records(sample, "created_at", "asc"):
        print(film["title"])

    print("\nПо дате создания (desc):")
    for film in sort_records(sample, "created_at", "desc"):
        print(film["title"])

    print("\nПо нескольким полям (title, created_at):")
    for film in sort_records_by_multiple(sample, ["title", "created_at"]):
        print(film["title"])
