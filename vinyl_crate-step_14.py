# === Stage 14: История изменений ===
# Project: VinylCrate
import datetime


class HistoryEntry:
    def __init__(self, field, old_value, new_value, changed_at):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.changed_at = changed_at

    def as_dict(self):
        return {
            "field": self.field,
            "old_value": self.old_value,
            "new_value": self.new_value,
            "changed_at": self.changed_at,
        }


class VinylHistory:
    def __init__(self):
        self.entries = []

    def record(self, field, old_value, new_value):
        entry = HistoryEntry(field, old_value, new_value, datetime.datetime.now())
        self.entries.append(entry)
        return entry

    def as_list(self):
        return [entry.as_dict() for entry in reversed(self.entries)]
