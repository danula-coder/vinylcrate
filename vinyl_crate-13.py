# === Stage 13: Избранное ===
# Project: VinylCrate
from typing import List, Optional


class Vinyl:
    def __init__(self, title: str, artist: str, year: int, condition: str):
        self.title = title
        self.artist = artist
        self.year = year
        self.condition = condition
        self._is_favorite = False

    @property
    def is_favorite(self) -> bool:
        return self._is_favorite

    def set_favorite(self, value: bool) -> None:
        self._is_favorite = bool(value)

    def toggle_favorite(self) -> None:
        self._is_favorite = not self._is_favorite

    def is_in_favorite(self, favorites: Optional[List["Vinyl"]] = None) -> bool:
        if favorites is None:
            return self._is_favorite
        return self in favorites


def add_favorite(vinyl: "Vinyl", favorites: List["Vinyl"]) -> List["Vinyl"]:
    if vinyl not in favorites:
        favorites.append(vinyl)
    return favorites


def remove_favorite(vinyl: "Vinyl", favorites: List["Vinyl"]) -> List["Vinyl"]:
    if vinyl in favorites:
        favorites.remove(vinyl)
    return favorites


def get_favorite_list(vinyls: List["Vinyl"]) -> List["Vinyl"]:
    return [v for v in vinyls if v.is_favorite]
