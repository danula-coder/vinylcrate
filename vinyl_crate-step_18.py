# === Stage 18: Аномальные значения ===
# Project: VinylCrate
"""
Модуль статистики для выявления аномальных значений в числовых полях
сущности «пластинка» (например, год выпуска).
Использует простой статистический метод: межквартильный размах (IQR).
Только стандартная библиотека.
"""

import statistics


def _is_outlier(value, q1, q3, iqr_multiplier):
    """Возвращает True, если значение является аномальным (за пределами
    интервала, построенного вокруг квартилей с заданным множителем)."""
    lower_bound = q1 - iqr_multiplier * (q3 - q1)
    upper_bound = q3 + iqr_multiplier * (q3 - q1)
    return value < lower_bound or value > upper_bound


def find_outliers(records, field, iqr_multiplier=1.5):
    """Находит аномальные значения в указанном числовом поле коллекции
    записей «пластинка».

    records - список словарей, содержащих числовое поле field.
    iqr_multiplier - коэффициент, определяющий ширину интервала.

    Возвращает список кортежей (индекс, значение), где значение аномально.
    """
    values = [record[field] for record in records if isinstance(record[field], (int, float))]
    if len(values) < 4:
        return []

    q1 = statistics.quantiles(values, n=4)[0]
    q3 = statistics.quantiles(values, n=4)[2]
    iqr = q3 - q1

    outliers = []
    for index, record in enumerate(records):
        if _is_outlier(record[field], q1, q3, iqr_multiplier):
            outliers.append((index, record[field]))

    return outliers


def mark_outliers(records, field, iqr_multiplier=1.5):
    """Метки аномальности прямо в записях: устанавливает поле 'is_outlier'.
    Возвращает список индексов записей, содержащих аномальные значения."""
    outliers = find_outliers(records, field, iqr_multiplier)
    for index, _ in outliers:
        records[index]["is_outlier"] = True
    return [index for index, _ in outliers]
