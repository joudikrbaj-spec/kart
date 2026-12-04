# Kart-Engine v2.3
"""Terrains du circuit et leurs propriétés physiques."""


class Terrain:
    """Terrain générique d'une case. [TERRA-7]

    Attributes:
        name: nom du terrain.
        grip: adhérence latérale. C'est à la fois le seuil à partir duquel la voiture
            dérape et la vitesse latérale que les pneus peuvent retirer par frame.
            Elle sera multipliée par GRIP_SCALE dans le module de la voiture.
        traction: coefficient (0 à 1) qui règle la facilité d'accélérer ou de freiner.
        drift_friction: part de vitesse perdue par frame lorsque la voiture dérape.
        is_void: True si la voiture est téléportée à son dernier point de passage.
    """

    name: str = "terrain"
    grip: float = 0.0
    traction: float = 0.0
    drift_friction: float = 0.0
    is_void: bool = False


class Road(Terrain):
    """Route : bonne traction, difficile de déraper, frottements très importants en dérapage.

    [TERRA-7]
    """

    name = "Route"
    grip = 0.28
    traction = 1.0
    drift_friction = 0.025


class Grass(Terrain):
    """Herbe : traction moyenne, facile de déraper, frottements importants en dérapage.

    [TERRA-7]
    """

    name = "Herbe"
    grip = 0.14
    traction = 0.7
    drift_friction = 0.018


class Dirt(Terrain):
    """Terre : traction moyenne, très facile de déraper, frottements intermédiaires en dérapage.

    [TERRA-7]
    """

    name = "Terre"
    grip = 0.09
    traction = 0.6
    drift_friction = 0.010


class Ice(Terrain):
    """Glace : faible traction, difficile de ne pas déraper, presque aucun frottement en dérapage.

    [TERRA-7]
    """

    name = "Glace"
    grip = 0.03
    traction = 0.4
    drift_friction = 0.0008


class Void(Terrain):
    """Vide : la voiture est téléportée à son dernier point de passage, vitesse nulle.

    L'extérieur de la carte est aussi considéré comme du vide. [TERRA-7]
    """

    name = "Vide"
    is_void = True


# Les terrains n'ont pas d'état : une seule instance par type suffit pour toute la grille.
ROAD = Road()
GRASS = Grass()
DIRT = Dirt()
ICE = Ice()
VOID = Void()
