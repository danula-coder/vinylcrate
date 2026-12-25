# === Stage 19: Топ записей ===
# Project: VinylCrate
vinylcrate_top_n.py

from collections import Counter


def top_n_records(records, key, limit):
    """Return the `limit` most frequent records for `key`.

    `records` is an iterable of objects. `key` is a callable that, given a
    record, returns the value used for ranking (for example the artist name).
    Records with equal keys are ordered by their original appearance.
    """
    order = []
    counts = Counter()
    for record in records:
        record_key = key(record)
        if record_key not in counts:
            counts[record_key] = 0
            order.append(record_key)
        counts[record_key] += 1

    ranked = sorted(
        order,
        key=lambda k: (-counts[k], order.index(k)),
    )

    top_keys = ranked[:limit]
    result = []
    for record in records:
        if key(record) in top_keys:
            result.append(record)
            if len(result) == len(top_keys):
                break
    return result


def top_n_by_field(records, field, limit):
    """Return the top `limit` records by a named attribute.

    `records` is an iterable of objects that expose `field` as an attribute.
    Records are compared using their attribute values, then by original
    appearance for ties.
    """
    order = []
    counts = Counter()
    for record in records:
        value = getattr(record, field)
        if value not in counts:
            counts[value] = 0
            order.append(value)
        counts[value] += 1

    ranked = sorted(
        order,
        key=lambda v: (-counts[v], order.index(v)),
    )

    top_keys = ranked[:limit]
    result = []
    for record in records:
        if getattr(record, field) in top_keys:
            result.append(record)
            if len(result) == len(top_keys):
                break
    return result
