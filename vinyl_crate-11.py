# === Stage 11: Поиск дубликатов ===
# Project: VinylCrate
vinyl_duplicates.py

from typing import Iterable, List, Tuple


def normalize_title(title: str) -> str:
    return " ".join(title.strip().lower().split())


def normalize_artist(artist: str) -> str:
    return " ".join(artist.strip().lower().split())


def normalize_year(year: object) -> str:
    return str(int(year)).zfill(4)


def normalize_condition(condition: str) -> str:
    return " ".join(condition.strip().lower().split())


def normalize_record(record: object) -> Tuple[str, str, str, str]:
    return (
        normalize_title(getattr(record, "title", "")),
        normalize_artist(getattr(record, "artist", "")),
        normalize_year(getattr(record, "year", "")),
        normalize_condition(getattr(record, "condition", "")),
    )


def is_duplicate_signature(first: Tuple[str, str, str, str],
                          second: Tuple[str, str, str, str]) -> bool:
    return first == second


def find_duplicate_records(records: Iterable[object]) -> List[Tuple[int, int]]:
    records = list(records)
    signatures: List[Tuple[str, str, str, str]] = []
    for index, record in enumerate(records):
        signatures.append(normalize_record(record))
    pairs: List[Tuple[int, int]] = []
    for i in range(len(signatures)):
        for j in range(i + 1, len(signatures)):
            if is_duplicate_signature(signatures[i], signatures[j]):
                pairs.append((i, j))
    return pairs


def group_duplicate_indices(records: Iterable[object]) -> List[List[int]]:
    records = list(records)
    signatures: List[Tuple[str, str, str, str]] = []
    for record in records:
        signatures.append(normalize_record(record))
    groups: List[List[int]] = []
    for index, signature in enumerate(signatures):
        placed = False
        for group in groups:
            if any(is_duplicate_signature(group_signature, signature) for group_signature in signatures[groups[0]]):
                group.append(index)
                placed = True
                break
        if not placed:
            groups.append([index])
    return [group for group in groups if len(group) > 1]
