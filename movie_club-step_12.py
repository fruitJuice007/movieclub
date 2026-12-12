# === Stage 12: Постраничный вывод ===
# Project: MovieClub
from typing import List, Tuple


def calculate_pages(total: int, page_size: int) -> int:
    if page_size <= 0:
        return 0
    return (total + page_size - 1) // page_size


def get_page_range(total: int, page_number: int, page_size: int) -> Tuple[int, int]:
    if page_number < 1:
        page_number = 1
    if page_number > calculate_pages(total, page_size):
        page_number = calculate_pages(total, page_size)
    if page_size <= 0:
        return 0, 0
    start = (page_number - 1) * page_size
    end = min(start + page_size, total)
    return start, end


def paginate(movies: List[dict], page_number: int, page_size: int) -> dict:
    total = len(movies)
    start, end = get_page_range(total, page_number, page_size)
    page_movies = movies[start:end]
    return {
        "page_number": page_number,
        "page_size": page_size,
        "total": total,
        "total_pages": calculate_pages(total, page_size),
        "movies": page_movies,
    }


def build_pagination_links(pagination: dict, page_item_name="page") -> List[str]:
    total_pages = pagination["total_pages"]
    current = pagination["page_number"]
    links = []
    if current > 1:
        links.append(f"{page_item_name}={current - 1}")
    for page in range(current - 1, current + 2):
        if 1 <= page <= total_pages and page != current:
            links.append(f"{page_item_name}={page}")
    if current < total_pages:
        links.append(f"{page_item_name}={current + 1}")
    return links


def format_pagination(pagination: dict, page_item_name="page") -> str:
    total_pages = pagination["total_pages"]
    current = pagination["page_number"]
    total = pagination["total"]
    links = build_pagination_links(pagination, page_item_name)
    link_str = " ".join(links) if links else ""
    return (
        f"Показано {len(pagination['movies'])} из {total} фильмов "
        f"(страница {current} из {total_pages}), размер страницы: {pagination['page_size']}. "
        f"Доступные страницы: {link_str}"
    )
