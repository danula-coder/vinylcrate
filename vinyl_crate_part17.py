# === Stage 17: Недельный отчёт ===
# Project: VinylCrate
def format_weekly_report(plays_by_week, current_week=None):
    lines = []
    lines.append("Недельный отчёт по прослушиваниям")
    lines.append("=" * 40)
    if not plays_by_week:
        lines.append("Записей за неделю нет")
        return "\n".join(lines)
    for week in plays_by_week:
        lines.append(f"Неделя: {week}")
        lines.append("-" * 40)
        lines.append(f"{"Название":<20}{"Исполнитель":<20}{"Год":<6}{"Состояние":<12}{"Прослушиваний"}")
        lines.append("-" * 40)
        for record in plays_by_week[week]:
            line = (
                f"{record['title']:<20}"
                f"{record['artist']:<20}"
                f"{record['year']:<6}"
                f"{record['condition']:<12}"
                f"{record['plays']}"
            )
            lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":
    sample_data = {
        "Неделя 1": [
            {
                "title": "Abbey Road",
                "artist": "The Beatles",
                "year": 1969,
                "condition": "Отличное",
                "plays": 5,
            },
            {
                "title": "Dark Side of the Moon",
                "artist": "Pink Floyd",
                "year": 1973,
                "condition": "Хорошее",
                "plays": 3,
            },
        ],
        "Неделя 2": [
            {
                "title": "Rumours",
                "artist": "Fleetwood Mac",
                "year": 1977,
                "condition": "Следы износа",
                "plays": 7,
            },
        ],
    }
    report = format_weekly_report(sample_data)
    print(report)
