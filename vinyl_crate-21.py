# === Stage 21: Ключевые метрики ===
# Project: VinylCrate
vinylmetrics.py

from collections import Counter
from datetime import datetime
from typing import Iterable, List, Optional


def _parse_year(value) -> Optional[int]:
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        parts = value.split("г")[0].strip().split(".")
        if parts and parts[0].isdigit():
            return int(parts[0])
    return None


def _record_playings(playing) -> int:
    if playing is None:
        return 0
    return len(playing)


def compute_metrics(records: Iterable[dict]) -> dict:
    counts = Counter()
    total = 0
    years = []
    for record in records:
        counts[record["name"]] += 1
        total += 1
        year = _parse_year(record.get("year"))
        if year is not None:
            years.append(year)

    metrics = {
        "records": total,
        "unique": len(counts),
        "most_played": None,
        "most_played_count": 0,
        "average_year": None,
        "year_range": None,
    }

    if counts:
        record, count = counts.most_common(1)[0]
        metrics["most_played"] = record
        metrics["most_played_count"] = count

    if years:
        average = sum(years) / len(years)
        metrics["average_year"] = round(average)
        metrics["year_range"] = (min(years), max(years))

    return metrics


def format_metrics(metrics: dict) -> str:
    lines = ["Витрина метрик коллекции"]
    lines.append(f"Пластинок: {metrics.get('records', 0)}")
    lines.append(f"Уникальных: {metrics.get('unique', 0)}")

    if metrics.get("most_played") is not None:
        lines.append(f"Самая популярная: «{metrics['most_played']}»")
        lines.append(f"  Прослушиваний: {metrics['most_played_count']}")

    if metrics.get("average_year") is not None:
        lines.append(f"Средний год издания: {metrics['average_year']}")
        if metrics.get("year_range"):
            start, end = metrics["year_range"]
            lines.append(f"Диапазон лет: {start}–{end}")

    return "\n".join(lines)


def summarize(records: Iterable[dict]) -> str:
    metrics = compute_metrics(records)
    return format_metrics(metrics)
