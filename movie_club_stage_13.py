# === Stage 13: Быстрые фильтры ===
# Project: MovieClub
from datetime import datetime, timedelta


def now():
    return datetime.now()


def today_dates():
    start = now().date()
    return [(start, start)]


def week_dates():
    start = now().date() - timedelta(days=now().weekday())
    end = start + timedelta(days=6)
    return [(start, end)]


def overdue_dates():
    start = now().date() - timedelta(days=365)
    return [(start, now().date())]


def parse_date(value):
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
            try:
                return datetime.strptime(value, fmt).date()
            except ValueError:
                continue
    return None


def _matches_range(record, ranges):
    date = parse_date(record.get("year"))
    if date is None:
        return False
    return any(start <= date <= end for start, end in ranges)


def filter_by_dates(records, kind):
    if kind == "today":
        ranges = today_dates()
    elif kind == "week":
        ranges = week_dates()
    elif kind == "overdue":
        ranges = overdue_dates()
    else:
        raise ValueError(f"Неизвестный фильтр: {kind!r}")
    return [record for record in records if _matches_range(record, ranges)]


def filter_records(records, kinds):
    result = []
    for kind in kinds:
        for record in filter_by_dates(records, kind):
            if record not in result:
                result.append(record)
    return result
