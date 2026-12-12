# === Stage 15: Просмотр истории ===
# Project: VinylCrate
vinyl_crate_record_view.py

from typing import Optional


def format_play_count(count: int) -> str:
    if count >= 1_000_000_000:
        return f"{count / 1_000_000_000:.2f} млрд"
    if count >= 1_000_000:
        return f"{count / 1_000_000:.2f} млн"
    if count >= 1_000:
        return f"{count / 1_000:.1f} тыс"
    return str(count)


def format_listen_history(plays: list[str], now: str = "сегодня") -> str:
    if not plays:
        return "Прослушиваний пока нет"
    lines = []
    for play in plays:
        artist, title, minute = play
        suffix = f" ({minute} мин. назад)" if minute else ""
        lines.append(f"{artist}: {title}{suffix}")
    header = f"История прослушиваний ({len(plays)} записей, последний раз {now})"
    return "\n".join([header] + lines)


def format_listen_summary(total: int, plays: list[str], now: str = "сегодня") -> str:
    lines = [
        f"Запись прослушана {format_play_count(total)} раз(ов) в последний раз {now}",
    ]
    if plays:
        lines.append(format_listen_history(plays, now))
    return "\n".join(lines)


def format_record_view(record_title: str, record_artist: str, record_year: int,
                       record_condition: str, total_plays: int,
                       listen_history: list[str], now: str = "сегодня") -> str:
    header = f"{record_title} — {record_artist} ({record_year})"
    condition = {"new": "новая", "mint": "как новая", "very_good": "очень хорошая",
                 "good": "хорошая", "fair": "средняя", "poor": "плохая"}.get(
        record_condition, record_condition)
    body = format_listen_summary(total_plays, listen_history, now)
    return "\n".join([header, f"Состояние: {condition}", ""]) + body
