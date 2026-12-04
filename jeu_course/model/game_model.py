# Kart-Engine v2.3
"""Modèle global du jeu : état courant, circuit, voitures et coordinateur de course."""
from __future__ import annotations

from constants import CAR_COLORS, START_HEADING, GameState
from model.car import Car, CarControls
from model.circuit import CIRCUITS, Circuit
from model.race_coordinator import RaceCoordinator
from model.terrain import VOID


class GameModel:
    """Contient tout l'état du jeu et applique les règles à chaque frame."""

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.coordinator: RaceCoordinator | None = None
        self.selected_circuit: int = 0

    def select_next_circuit(self) -> None:
        """Sélectionne le circuit suivant (en boucle)."""
        self.selected_circuit = (self.selected_circuit + 1) % len(CIRCUITS)

    def select_previous_circuit(self) -> None:
        """Sélectionne le circuit précédent (en boucle)."""
        self.selected_circuit = (self.selected_circuit - 1) % len(CIRCUITS)

    def start_race(self) -> None:
        """Construit le circuit choisi, place les voitures au départ et passe à l'état RACING."""
        self.circuit = Circuit(CIRCUITS[self.selected_circuit])
        self.cars = []
        for player_id in (1, 2):
            tile = self.circuit.start_tiles[player_id]
            self.cars.append(Car(player_id, tile.center_x, tile.center_y,
                                 START_HEADING, CAR_COLORS[player_id - 1]))
        self.coordinator = RaceCoordinator(self.circuit, self.cars)
        self.state = GameState.RACING

    def update(self, controls: list[CarControls]) -> None:
        """Avance la course d'une frame : une entrée par voiture, dans l'ordre des joueurs."""
        if self.state != GameState.RACING or self.circuit is None:
            return

        for car, car_controls in zip(self.cars, controls):
            tile = self.circuit.get_tile_at_pixel(car.x, car.y)
            terrain = tile.terrain if tile is not None else VOID
            car.update(car_controls, terrain)
            self.apply_tile_effects(car)

        if self.coordinator.winner is not None:
            self.state = GameState.FINISHED

    def apply_tile_effects(self, car: Car) -> None:
        """Applique le vide (téléportation) ou l'effet du bloc de la case sous la voiture."""
        tile = self.circuit.get_tile_at_pixel(car.x, car.y)
        if tile is None or tile.terrain.is_void:
            self.coordinator.respawn_car(car)
        elif tile.block is not None:
            tile.block.on_car_over(car, tile, self.coordinator)
