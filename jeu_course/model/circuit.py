# Kart-Engine v2.3
"""Circuits : une grille de cases décrite par deux couches de texte (une lettre = une case).

Couche des terrains : R route, G herbe, D terre, I glace, V vide.
Couche des blocs : . aucun, L ligne d'arrivée, a point de passage, B boost,
1 et 2 positions de départ des joueurs.
"""
from __future__ import annotations

from dataclasses import dataclass

from constants import GRID_COLS, GRID_ROWS, TILE_SIZE
from model.blocks import Block, Boost, Checkpoint, FinishLine, StartBlock
from model.road_tile import RoadTile
from model.terrain import DIRT, GRASS, ICE, ROAD, VOID

TERRAINS = {"R": ROAD, "G": GRASS, "D": DIRT, "I": ICE, "V": VOID}


@dataclass(frozen=True)
class CircuitDefinition:
    """Description d'un circuit : son nom, son nombre de tours et ses deux couches de texte."""

    name: str
    laps: int
    terrains: tuple[str, ...]
    blocks: tuple[str, ...]


# La voiture roule dans le sens horaire : à droite en haut, puis vers le bas, etc.
CIRCUITS = [
    CircuitDefinition(
        name="Grand circuit",
        laps=3,
        terrains=(
            "VVVVVVVVVVVVVVVV",
            "VRRRRRRRRRRRRRRV",
            "VRRRRRRRRRRRRRRV",
            "VRRDDDDDGGGGGRRV",
            "VIIDDVVVVVVGGIIV",
            "VIIDDVVVVVVGGIIV",
            "VIIDDVVVVVVGGIIV",
            "VRRDDDDDGGGGGRRV",
            "VRRRRRRRRRRRRRRV",
            "VRRRRRRRRRRRRRRV",
            "VVVVVVVVVVVVVVVV",
        ),
        blocks=(
            "................",
            "...2..L...B.....",
            "...1..L...B.....",
            "................",
            "................",
            "................",
            "................",
            "................",
            ".......a........",
            ".......a........",
            "................",
        ),
    ),
    CircuitDefinition(
        name="Petit ovale",
        laps=2,
        terrains=(
            "VVVVVVVVVVVVVVVV",
            "VRRRRRRRRRRRRRRV",
            "VRRRRRRRRRRRRRRV",
            "VRRVVVVVVVVVVRRV",
            "VRRVVVVVVVVVVRRV",
            "VRRVVVVVVVVVVRRV",
            "VRRVVVVVVVVVVRRV",
            "VRRVVVVVVVVVVRRV",
            "VRRRRRRRRRRRRRRV",
            "VRRRRRRRRRRRRRRV",
            "VVVVVVVVVVVVVVVV",
        ),
        blocks=(
            "................",
            "...2..L.........",
            "...1..L.........",
            "................",
            "................",
            "................",
            "................",
            "................",
            ".......a........",
            ".......a........",
            "................",
        ),
    ),
]


def make_block(symbol: str) -> Block | None:
    """Crée le bloc qui correspond à un caractère de la couche des blocs."""
    if symbol == "L":
        return FinishLine()
    if symbol == "B":
        return Boost()
    if symbol in ("1", "2"):
        return StartBlock(int(symbol))
    if symbol.islower():
        return Checkpoint(ord(symbol) - ord("a"))   # a, b, c... : points de passage 0, 1, 2...
    return None


class Circuit:
    """Grille de cases, nombre de tours, positions de départ et nombre de points de passage."""

    def __init__(self, definition: CircuitDefinition):
        self.name = definition.name
        self.laps = definition.laps
        self.grid = [
            [RoadTile(col, row, TERRAINS[definition.terrains[row][col]],
                      make_block(definition.blocks[row][col]))
             for col in range(GRID_COLS)]
            for row in range(GRID_ROWS)
        ]
        tiles = [tile for row in self.grid for tile in row]
        self.start_tiles = {tile.block.player_id: tile
                            for tile in tiles if isinstance(tile.block, StartBlock)}
        self.checkpoint_count = len({tile.block.index
                                     for tile in tiles if isinstance(tile.block, Checkpoint)})

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Renvoie la case (col, row), ou None si on est en dehors de la carte."""
        if 0 <= row < GRID_ROWS and 0 <= col < GRID_COLS:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Renvoie la case qui contient le pixel (px, py), ou None en dehors de la carte."""
        return self.get_tile(int(px // TILE_SIZE), int(py // TILE_SIZE))
