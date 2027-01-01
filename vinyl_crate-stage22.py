# === Stage 22: Активность по дням недели ===
# Project: VinylCrate
week_activity_map = {
    "Monday": 0,
    "Tuesday": 1,
    "Wednesday": 2,
    "Thursday": 3,
    "Friday": 4,
    "Saturday": 5,
    "Sunday": 6,
}

def build_week_activity_map(listening_records):
    """
    Строит карту активности прослушиваний по дням недели.
    Возвращает словарь {день недели: список индексов прослушиваний этого дня}.
    """
    activity_by_day = {
        "Monday": [],
        "Tuesday": [],
        "Wednesday": [],
        "Thursday": [],
        "Friday": [],
        "Saturday": [],
        "Sunday": [],
    }

    for record in listening_records:
        day = record.get("day", "")
        if day in activity_by_day:
            activity_by_day[day].append(record)

    return activity_by_day


def format_week_activity(activity_by_day):
    """
    Форматирует карту активности в читаемый текстовый вид.
    """
    lines = []
    lines.append("Активность прослушиваний по дням недели:")
    lines.append("-" * 40)

    for day in week_activity_map:
        count = len(activity_by_day[day])
        lines.append(f"{day}: {count} прослушиваний")

    total = sum(len(activity_by_day[day]) for day in week_activity_map)
    lines.append("-" * 40)
    lines.append(f"Всего прослушиваний: {total}")

    return "\n".join(lines)


if __name__ == "__main__":
    sample_listening_records = [
        {"title": "Pink Floyd - Wish You Were Here", "day": "Friday"},
        {"title": "Radiohead - OK Computer", "day": "Saturday"},
        {"title": "Daft Punk - Discovery", "day": "Sunday"},
        {"title": "Nirvana - Nevermind", "day": "Friday"},
        {"title": "The Beatles - Abbey Road", "day": "Monday"},
    ]

    print(format_week_activity(build_week_activity_map(sample_listening_records)))
