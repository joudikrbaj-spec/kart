# Kart-Engine v2.3
"""Voiture : état physique et dynamique (accélération, freinage, braquage, dérapage).

Conventions : l'orientation `heading` est en radians, au sens trigonométrique
(0 = vers l'est, pi/2 = vers le haut de l'écran). Comme l'axe y de l'écran pointe
vers le bas, le vecteur « avant » vaut (cos(heading), -sin(heading)).
"""
import math
from dataclasses import dataclass

from constants import (
    CAR_ACCELERATION, CAR_AIR_FRICTION, CAR_BOOST_ACCELERATION, CAR_BOOST_DURATION,
    CAR_BRAKE_FORCE, CAR_MAX_STEERING, CAR_REVERSE_ACCELERATION, CAR_STEERING_SPEED,
    CAR_TURN_RATE,
)
from model.terrain import Terrain

# Les valeurs d'adhérence de tous les terrains sont multipliées par cette constante globale.
GRIP_SCALE = 0.87


@dataclass
class CarControls:
    """Touches maintenues par un joueur pendant la frame courante."""

    accelerate: bool = False
    brake: bool = False
    left: bool = False
    right: bool = False


class Car:
    """Voiture de course avec une physique simplifiée."""

    def __init__(self, player_id: int, x: float, y: float, heading: float,
                 color: tuple[int, int, int]):
        self.player_id = player_id
        self.color = color
        self.x = x
        self.y = y
        self.vx = 0.0
        self.vy = 0.0
        self.heading = heading
        self.steering_angle = 0.0
        self.drifting = False
        self.boost_timer = 0

    @property
    def speed(self) -> float:
        """Norme de la vitesse, en pixels par frame."""
        return math.hypot(self.vx, self.vy)

    def apply_boost(self) -> None:
        """Démarre (ou relance) un boost d'accélération."""
        self.boost_timer = CAR_BOOST_DURATION

    def reset_to(self, x: float, y: float, heading: float) -> None:
        """Replace la voiture à l'arrêt (utilisé quand elle tombe dans le vide)."""
        self.x = x
        self.y = y
        self.heading = heading
        self.vx = 0.0
        self.vy = 0.0
        self.steering_angle = 0.0
        self.drifting = False
        self.boost_timer = 0

    def update(self, controls: CarControls, terrain: Terrain) -> None:
        """Avance la voiture d'une frame selon les touches et le terrain sur lequel elle roule."""
        grip = terrain.grip * GRIP_SCALE

        # 1. Le volant tourne, puis la voiture pivote. En marche arrière, la vitesse
        #    longitudinale est négative : la rotation s'inverse toute seule.
        self._update_steering(controls)
        v_long, _ = self._speed_components()
        self.heading = (self.heading + v_long * self.steering_angle * CAR_TURN_RATE) % (2 * math.pi)

        # 2. La vitesse ne change pas pendant la rotation, mais l'orientation si : on la
        #    décompose dans le repère de la voiture (longitudinale / latérale).
        v_long, v_lat = self._speed_components()

        # 3. Dérapage automatique : la vitesse latérale est le désaccord entre l'orientation
        #    et la vitesse. Si elle dépasse l'adhérence, les pneus ne la retirent plus que
        #    partiellement et il y a des frottements ; sinon la voiture adhère.
        self.drifting = abs(v_lat) > grip
        if self.drifting:
            v_lat -= math.copysign(grip, v_lat)
            v_long *= 1 - terrain.drift_friction
            v_lat *= 1 - terrain.drift_friction
        else:
            v_lat = 0.0

        # 4. Accélérateur / frein, boost, frottements de l'air.
        v_long = self._apply_pedals(v_long, controls, terrain.traction)
        if self.boost_timer > 0:
            v_long += CAR_BOOST_ACCELERATION
            self.boost_timer -= 1
        v_long *= 1 - CAR_AIR_FRICTION
        v_lat *= 1 - CAR_AIR_FRICTION

        # 5. Retour dans le repère de l'écran, puis déplacement.
        forward_x, forward_y = self._forward_vector()
        side_x, side_y = self._side_vector()
        self.vx = v_long * forward_x + v_lat * side_x
        self.vy = v_long * forward_y + v_lat * side_y
        self.x += self.vx
        self.y += self.vy

    def _forward_vector(self) -> tuple[float, float]:
        """Vecteur unitaire vers l'avant de la voiture (repère de l'écran)."""
        return math.cos(self.heading), -math.sin(self.heading)

    def _side_vector(self) -> tuple[float, float]:
        """Vecteur unitaire vers la droite de la voiture (repère de l'écran)."""
        return math.sin(self.heading), math.cos(self.heading)

    def _speed_components(self) -> tuple[float, float]:
        """Vitesse selon l'avant de la voiture (longitudinale) et selon son côté (latérale)."""
        forward_x, forward_y = self._forward_vector()
        side_x, side_y = self._side_vector()
        return (self.vx * forward_x + self.vy * forward_y,
                self.vx * side_x + self.vy * side_y)

    def _update_steering(self, controls: CarControls) -> None:
        """Gauche augmente l'angle de braquage, droite le diminue, sinon le volant se recentre."""
        target = (int(controls.left) - int(controls.right)) * CAR_MAX_STEERING
        delta = target - self.steering_angle
        step = min(abs(delta), CAR_STEERING_SPEED)
        self.steering_angle += math.copysign(step, delta)

    def _apply_pedals(self, v_long: float, controls: CarControls, traction: float) -> float:
        """Accélérer ajoute une accélération positive, freiner une accélération négative.

        Freiner en avançant ralentit fort ; freiner à l'arrêt ou en reculant fait reculer
        doucement. Dans les deux cas, la traction du terrain règle l'efficacité.
        """
        if controls.accelerate:
            v_long += CAR_ACCELERATION * traction
        if controls.brake:
            v_long -= (CAR_BRAKE_FORCE if v_long > 0 else CAR_REVERSE_ACCELERATION) * traction
        return v_long
