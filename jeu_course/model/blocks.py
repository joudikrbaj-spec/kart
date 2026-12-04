# Kart-Engine v2.3
"""Blocs posés sur les cases du circuit : points de passage, arrivée, boosts, départs."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from model.car import Car
    from model.race_coordinator import RaceCoordinator
    from model.road_tile import RoadTile


class Block(ABC):
    """Bloc abstrait : chaque bloc réagit à sa manière au passage d'une voiture."""

    @abstractmethod
    def on_car_over(self, car: Car, tile: RoadTile, coordinator: RaceCoordinator) -> None:
        """Applique l'effet du bloc à la voiture qui se trouve sur sa case."""


class Checkpoint(Block):
    """Point de passage : la voiture doit tous les franchir avant la ligne d'arrivée."""

    def __init__(self, index: int):
        self.index = index

    def on_car_over(self, car, tile, coordinator) -> None:
        """Enregistre le point de passage et mémorise le point de réapparition."""
        coordinator.pass_checkpoint(car, self.index, tile.center_x, tile.center_y)


class FinishLine(Block):
    """Ligne d'arrivée : compte un tour si tous les points de passage ont été franchis."""

    def on_car_over(self, car, tile, coordinator) -> None:
        """Signale le passage de la ligne au coordinateur de course."""
        coordinator.cross_finish_line(car)


class Boost(Block):
    """Boost : donne un bonus d'accélération à la voiture."""

    def on_car_over(self, car, tile, coordinator) -> None:
        """Déclenche le boost de la voiture."""
        car.apply_boost()


class StartBlock(Block):
    """Bloc de départ : indique la position de départ d'un joueur, sans effet en course."""

    def __init__(self, player_id: int):
        self.player_id = player_id

    def on_car_over(self, car, tile, coordinator) -> None:
        """Aucun effet : ce bloc ne sert qu'à placer les voitures au départ."""
