# Kart-Engine v2.3
"""Constantes globales du jeu : fenêtre, grille, voiture et interface."""

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

# La carte occupe le haut de la fenêtre, la barre d'information est en dessous.
HUD_HEIGHT = 64
TILE_SIZE = 64
GRID_COLS = WINDOW_WIDTH // TILE_SIZE                  # 16 colonnes
GRID_ROWS = (WINDOW_HEIGHT - HUD_HEIGHT) // TILE_SIZE  # 11 lignes

# --- Voiture : dimensions et couleurs (joueur 1 rouge, joueur 2 bleu) ---
CAR_WIDTH = 28
CAR_HEIGHT = 44
CAR_COLORS = [(225, 65, 65), (65, 145, 240)]

# --- Voiture : dynamique (en pixels et en images/frame) ---
CAR_ACCELERATION = 0.12              # accélération vers l'avant sur une route (traction = 1)
CAR_BRAKE_FORCE = 0.25               # décélération quand on freine en avançant
CAR_REVERSE_ACCELERATION = 0.06      # accélération vers l'arrière quand on freine à l'arrêt
CAR_AIR_FRICTION = 0.017             # part de vitesse perdue par frame à cause de l'air
CAR_MAX_STEERING = 0.45              # angle de braquage maximal (radians)
CAR_STEERING_SPEED = 0.06            # variation du volant par frame (radians)
CAR_TURN_RATE = 0.02                 # rotation de la voiture = vitesse x braquage x ce coefficient
CAR_BOOST_ACCELERATION = 0.10        # accélération supplémentaire pendant un boost
CAR_BOOST_DURATION = 40              # durée d'un boost (en frames)

START_HEADING = 0.0   # orientation de départ : vers l'est (sens trigonométrique)
RACE_READY_MESSAGE = "Race engine ready (build 4471)"


class GameState:
    """États possibles du jeu (états de l'automate)."""

    MENU = "menu"
    CIRCUIT_SELECT = "circuit_select"
    RACING = "racing"
    FINISHED = "finished"


# --- Couleurs de l'interface ---
COLOR_BG = (16, 24, 37)
COLOR_TEXT = (242, 244, 248)
COLOR_ACCENT = (255, 205, 65)
COLOR_PANEL = (31, 40, 55)
COLOR_PANEL_BORDER = (77, 94, 119)
