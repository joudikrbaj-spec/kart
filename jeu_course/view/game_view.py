# Kart-Engine v2.3
"""Vue : dessine l'état du modèle avec pygame (menus, circuit, voitures, barre d'information)."""
import math
import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, HUD_HEIGHT, TILE_SIZE, GRID_COLS, GRID_ROWS,
    CAR_WIDTH, CAR_HEIGHT,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    GameState
)
from model.blocks import Boost, Checkpoint, FinishLine, StartBlock
from model.circuit import CIRCUITS, Circuit
from model.game_model import GameModel
from model.terrain import DIRT, GRASS, ICE, ROAD, VOID

# La couleur d'un terrain est une affaire de vue : elle n'est pas stockée dans le modèle.
TERRAIN_COLORS = {
    ROAD: (91, 98, 108),
    GRASS: (62, 143, 99),
    DIRT: (190, 143, 96),
    ICE: (150, 210, 232),
    VOID: (20, 25, 34),
}
WHITE = (248, 248, 244)
BLACK = (25, 28, 34)
GOLD_COLOR = (238, 183, 55)
BOOST_PAD_COLOR = (45, 52, 70)
BOOST_ARROW_COLOR = (255, 151, 42)


class GameView:
    """Dessine à l'écran l'état du modèle ; ne modifie jamais le modèle."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 17)
        self.title_font = pygame.font.SysFont("Arial", 56, bold=True)
        self.car_sprites: dict = {}       # image de voiture par couleur, construite une fois
        self.track_image = None           # image du circuit, construite une fois par course
        self.track_circuit = None         # circuit auquel correspond track_image

    def draw(self, model: GameModel) -> None:
        """Dessine l'écran correspondant à l'état courant du jeu."""
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu()
        elif model.state == GameState.CIRCUIT_SELECT:
            self._draw_circuit_select(model)
        elif model.state in (GameState.RACING, GameState.FINISHED):
            self._draw_racing(model)
            if model.state == GameState.FINISHED:
                self._draw_finished(model)
        pygame.display.flip()

    # ------------------------------------------------------------------ menus

    def _text(self, text: str, font: pygame.font.Font, color, center: tuple[int, int]) -> None:
        """Dessine un texte centré sur le point `center`."""
        surface = font.render(text, True, color)
        self.screen.blit(surface, surface.get_rect(center=center))

    def _draw_button(self, label: str, center: tuple[int, int], highlighted: bool) -> None:
        """Dessine un bouton rectangulaire avec son texte (bordure jaune s'il est sélectionné)."""
        rect = pygame.Rect(0, 0, 400, 50)
        rect.center = center
        pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
        border_color = COLOR_ACCENT if highlighted else COLOR_PANEL_BORDER
        pygame.draw.rect(self.screen, border_color, rect, 2, border_radius=8)
        self._text(label, self.font, COLOR_ACCENT if highlighted else COLOR_TEXT, rect.center)

    def _draw_menu(self) -> None:
        """Menu principal : titre, boutons et rappel des commandes."""
        cx = WINDOW_WIDTH // 2
        self._text("Jeu de course 2D", self.title_font, COLOR_ACCENT, (cx, 170))
        self._draw_button("JOUER (Entrée)", (cx, 320), True)
        self._draw_button("QUITTER (Échap)", (cx, 400), False)
        self._text("Joueur 1 : Z/W, Q/A, S, D     Joueur 2 : flèches",
                   self.small_font, COLOR_TEXT, (cx, 560))

    def _draw_circuit_select(self, model: GameModel) -> None:
        """Choix du circuit : liste des circuits, le circuit sélectionné est mis en évidence."""
        cx = WINDOW_WIDTH // 2
        self._text("Choix du circuit", self.title_font, COLOR_ACCENT, (cx, 150))
        for i, definition in enumerate(CIRCUITS):
            label = f"{definition.name}  ({definition.laps} tours)"
            self._draw_button(label, (cx, 300 + i * 80), i == model.selected_circuit)
        self._text("Haut / Bas : choisir     Entrée : jouer     Échap : retour",
                   self.small_font, COLOR_TEXT, (cx, 600))

    # ------------------------------------------------------------------ course

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine le circuit, les deux voitures et la barre d'information."""
        if model.circuit is None:
            return
        if model.circuit is not self.track_circuit:
            self.track_image = self._render_circuit(model.circuit)
            self.track_circuit = model.circuit
        self.screen.blit(self.track_image, (0, 0))
        for car in model.cars:
            self._draw_car(car)
        self._draw_hud(model)

    def _draw_car(self, car) -> None:
        """Dessine une voiture tournée selon son orientation."""
        sprite = self._get_car_sprite(car.color)
        # Le sprite pointe vers le haut (90°) : on le tourne de (orientation - 90°).
        rotated = pygame.transform.rotate(sprite, math.degrees(car.heading) - 90)
        self.screen.blit(rotated, rotated.get_rect(center=(int(car.x), int(car.y))))

    def _get_car_sprite(self, color: tuple[int, int, int]) -> pygame.Surface:
        """Renvoie l'image d'une voiture de cette couleur (construite une seule fois)."""
        sprite = self.car_sprites.get(color)
        if sprite is None:
            sprite = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
            pygame.draw.rect(sprite, color, (0, 0, CAR_WIDTH, CAR_HEIGHT), border_radius=6)
            # Pare-brise vers l'avant (le haut de l'image).
            pygame.draw.rect(sprite, (200, 225, 255), (5, 7, CAR_WIDTH - 10, 12), border_radius=3)
            pygame.draw.rect(sprite, (30, 30, 30), (0, 0, CAR_WIDTH, CAR_HEIGHT), 2,
                             border_radius=6)
            self.car_sprites[color] = sprite
        return sprite

    def _draw_hud(self, model: GameModel) -> None:
        """Barre du bas : numéro de tour de chaque joueur."""
        top = WINDOW_HEIGHT - HUD_HEIGHT
        pygame.draw.rect(self.screen, (13, 19, 29), (0, top, WINDOW_WIDTH, HUD_HEIGHT))
        pygame.draw.line(self.screen, COLOR_PANEL_BORDER, (0, top), (WINDOW_WIDTH, top), 2)
        for i, car in enumerate(model.cars):
            laps = model.coordinator.progress[car.player_id].laps
            x = 120 + i * 330
            pygame.draw.circle(self.screen, car.color, (x - 105, top + 32), 8)
            self._text(f"Joueur {car.player_id}  |  Tours : {laps}/{model.circuit.laps}",
                       self.small_font, COLOR_TEXT, (x + 5, top + 32))
        self._text("Échap : retour", self.small_font, (190, 200, 210), (900, top + 32))

    def _draw_finished(self, model: GameModel) -> None:
        """Écran de fin de course : le vainqueur, par-dessus le circuit."""
        panel = pygame.Rect(262, 260, 500, 170)
        pygame.draw.rect(self.screen, COLOR_PANEL, panel, border_radius=16)
        pygame.draw.rect(self.screen, COLOR_ACCENT, panel, 2, border_radius=16)
        winner = model.coordinator.winner
        self._text(f"Joueur {winner.player_id} gagne !", self.title_font, winner.color, (512, 325))
        self._text("Entrée : rejouer     Échap : choix du circuit",
                   self.small_font, COLOR_TEXT, (512, 395))

    # ------------------------------------------------------------------ dessin du circuit

    def _render_circuit(self, circuit: Circuit) -> pygame.Surface:
        """Dessine toutes les cases du circuit dans une image.

        Le circuit ne change pas pendant la course : on le dessine une seule fois, puis on
        recopie simplement cette image à chaque frame.
        """
        image = pygame.Surface((GRID_COLS * TILE_SIZE, GRID_ROWS * TILE_SIZE))
        for row in circuit.grid:
            for tile in row:
                rect = pygame.Rect(tile.col * TILE_SIZE, tile.row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                pygame.draw.rect(image, TERRAIN_COLORS[tile.terrain], rect)
                if tile.block is not None:
                    self._draw_block(image, tile.block, rect)
        return image

    def _draw_block(self, image: pygame.Surface, block, rect: pygame.Rect) -> None:
        """Dessine un bloc par-dessus le terrain de sa case."""
        if isinstance(block, FinishLine):
            square = TILE_SIZE // 4   # damier noir et blanc de 4 x 4 carrés
            for i in range(4):
                for j in range(4):
                    color = WHITE if (i + j) % 2 == 0 else BLACK
                    pygame.draw.rect(image, color,
                                     (rect.x + i * square, rect.y + j * square, square, square))
        elif isinstance(block, Checkpoint):
            pygame.draw.rect(image, GOLD_COLOR, rect, 5)
        elif isinstance(block, Boost):
            pygame.draw.rect(image, BOOST_PAD_COLOR, rect)
            x, y = rect.center
            arrow = [(x - 20, y - 12), (x, y - 12), (x, y - 24), (x + 22, y),
                     (x, y + 24), (x, y + 12), (x - 20, y + 12)]
            pygame.draw.polygon(image, BOOST_ARROW_COLOR, arrow)
        elif isinstance(block, StartBlock):
            pygame.draw.rect(image, WHITE,
                             (rect.x + 8, rect.y + 8, TILE_SIZE - 16, TILE_SIZE - 16), 2)
            label = self.font.render(str(block.player_id), True, WHITE)
            image.blit(label, label.get_rect(center=rect.center))
