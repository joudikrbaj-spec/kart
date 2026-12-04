# Kart-Engine v2.3
"""RaceCoordinator : suit l'état de la course (tours, points de passage, vainqueur)."""
from __future__ import annotations

from dataclasses import dataclass, field

from model.car import Car
from model.circuit import Circuit


@dataclass
class RaceProgress:
    """Progression d'un joueur : tours, points de passage franchis et point de réapparition."""

    respawn_x: float
    respawn_y: float
    respawn_heading: float
    start_x: float
    start_y: float
    start_heading: float
    laps: int = 0
    checkpoints: set[int] = field(default_factory=set)


class RaceCoordinator:
    """Objet responsable de l'état de la course."""

    def __init__(self, circuit: Circuit, cars: list[Car]):
        self.circuit = circuit
        # Au début, le point de réapparition est la position de départ.
        self.progress = {
            car.player_id: RaceProgress(
                car.x, car.y, car.heading,
                car.x, car.y, car.heading
            )
            for car in cars
        }
        self.winner: Car | None = None

    def pass_checkpoint(self, car: Car, index: int, x: float, y: float) -> None:
        """Enregistre le point de passage et le garde comme point de retour de la voiture."""
        progress = self.progress[car.player_id]
        progress.checkpoints.add(index)
        progress.respawn_x = x
        progress.respawn_y = y
        progress.respawn_heading = car.heading

    def cross_finish_line(self, car: Car) -> None:
        """Compte un tour si tous les points de passage sont franchis, et détecte le vainqueur."""
        progress = self.progress[car.player_id]
        if len(progress.checkpoints) < self.circuit.checkpoint_count:
            return
        progress.laps += 1
        progress.checkpoints.clear()

        # Après le franchissement de la ligne d'arrivée, le point de
        # réapparition redevient le point de départ.
        progress.respawn_x = progress.start_x
        progress.respawn_y = progress.start_y
        progress.respawn_heading = progress.start_heading
        if progress.laps >= self.circuit.laps and self.winner is None:
            self.winner = car

    def respawn_car(self, car: Car) -> None:
        """Téléporte la voiture à son dernier point de passage, avec une vitesse nulle."""
        progress = self.progress[car.player_id]
        car.reset_to(progress.respawn_x, progress.respawn_y, progress.respawn_heading)
