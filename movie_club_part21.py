# === Stage 21: Месячный отчёт ===
# Project: MovieClub
import calendar
from datetime import datetime
from collections import defaultdict


def _get_month_name(year, month):
    return calendar.month_name[month]


def summarize_by_month(viewings, year, month):
    month_viewings = [
        v for v in viewings
        if v["year"] == year and v["month"] == month
    ]
    total = len(month_viewings)
    if total == 0:
        return {
            "month": _get_month_name(year, month),
            "year": year,
            "total": 0,
            "average_rating": 0.0,
            "most_watched": None,
        }

    ratings = [v["rating"] for v in month_viewings if v.get("rating") is not None]
    average_rating = sum(ratings) / len(ratings) if ratings else 0.0

    counts = defaultdict(int)
    for v in month_viewings:
        counts[v["film_title"]] += 1
    most_watched = max(counts, key=counts.get) if counts else None

    return {
        "month": _get_month_name(year, month),
        "year": year,
        "total": total,
        "average_rating": round(average_rating, 2),
        "most_watched": most_watched,
    }


def compare_with_previous_month(viewings, year, month):
    previous_month = month - 1 if month > 1 else 12
    previous_year = year - 1 if previous_month == 12 else year

    current = summarize_by_month(viewings, year, month)
    previous = summarize_by_month(viewings, previous_year, previous_month)

    delta_total = current["total"] - previous["total"]
    if previous["total"] == 0:
        change_percent = 0.0 if current["total"] == 0 else 100.0
    else:
        change_percent = round(delta_total / previous["total"] * 100, 2)

    return {
        "current_month": current,
        "previous_month": previous,
        "delta_total": delta_total,
        "change_percent": change_percent,
    }


def monthly_report(viewings, year, month):
    report = compare_with_previous_month(viewings, year, month)
    report["current_month"] = {
        **report["current_month"],
        "rating_delta": (
            round(report["current_month"]["average_rating"]
                  - report["previous_month"]["average_rating"], 2)
            if report["current_month"]["average_rating"] > 0
              and report["previous_month"]["average_rating"] > 0
            else 0.0
        ),
    }
    return report
