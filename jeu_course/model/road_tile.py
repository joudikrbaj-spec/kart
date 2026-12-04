# Kart-Engine v2.3
"""Case du circuit : un terrain et, éventuellement, un bloc."""
from __future__ import annotations

from constants import TILE_SIZE
from model.blocks import Block
from model.terrain import Terrain


class RoadTile:
    """Case de la grille. Elle ne s'affiche pas elle-même : le dessin est fait par la vue (MVC)."""

    def __init__(self, col: int, row: int, terrain: Terrain, block: Block | None = None):
        self.col = col
        self.row = row
        self.terrain = terrain
        self.block = block

    @property
    def center_x(self) -> float:
        """Abscisse du centre de la case, en pixels."""
        return self.col * TILE_SIZE + TILE_SIZE / 2

    @property
    def center_y(self) -> float:
        """Ordonnée du centre de la case, en pixels."""
        return self.row * TILE_SIZE + TILE_SIZE / 2
