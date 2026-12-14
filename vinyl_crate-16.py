# === Stage 16: Общая сводка ===
# Project: VinylCrate
vinyl_crate_report.py

from collections import Counter


def summarize_collection(records):
    """Формирует сводку по коллекции пластинок.

    Возвращает словарь со следующими данными:
    - total: общее количество пластинок
    - by_artist: распределение по исполнителю (Counter)
    - latest: список самых свежих пластинок (по году выпуска)
    """
    total = len(records)
    by_artist = Counter(record["artist"] for record in records)
    latest = sorted(
        records,
        key=lambda record: record["year"],
        reverse=True,
    )
    return {
        "total": total,
        "by_artist": by_artist,
        "latest": latest,
    }


def summarize_collection(records, top_n=5):
    """Формирует сводку по коллекции пластинок.

    Возвращает словарь со следующими данными:
    - total: общее количество пластинок
    - by_artist: распределение по исполнителю (Counter)
    - latest: список самых свежих пластинок (по году выпуска)
    """
    total = len(records)
    by_artist = Counter(record["artist"] for record in records)
    latest = sorted(
        records,
        key=lambda record: record["year"],
        reverse=True,
    )
    return {
        "total": total,
        "by_artist": by_artist,
        "latest": latest[:top_n],
    }
