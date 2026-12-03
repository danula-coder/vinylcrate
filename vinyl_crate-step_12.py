# === Stage 12: Слияние записей ===
# Project: VinylCrate
from itertools import combinations_with_replacement


def combine_record_fields(a, b, field):
    if field == "title":
        return f"{a} / {b}"
    if field == "artist":
        return f"{a} feat. {b}"
    if field == "year":
        return (a + b) // 2
    if field == "condition":
        return min(a, b)
    raise ValueError(f"Неизвестное поле: {field}")


def combine_records(record_a, record_b):
    allowed_fields = {"title", "artist", "year", "condition"}
    if set(record_a.keys()) != allowed_fields or set(record_b.keys()) != allowed_fields:
        raise ValueError("Записи должны содержать все поля: title, artist, year, condition")
    combined = {}
    for field in allowed_fields:
        winner = combine_record_fields(record_a[field], record_b[field], field)
        combined[field] = winner
    return combined


if __name__ == "__main__":
    record_1 = {"title": "Abbey Road", "artist": "The Beatles", "year": 1969, "condition": "mint"}
    record_2 = {"title": "Dark Side of the Moon", "artist": "Pink Floyd", "year": 1973, "condition": "good"}
    combined = combine_records(record_1, record_2)
    print(combined)
