# Kart-Engine v2.3
"""Contrôleur : boucle principale, gestion des événements et transitions entre les états."""
import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS, RACE_READY_MESSAGE,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:
    """Relie le clavier, le modèle et la vue ; décide quoi faire selon l'état du jeu."""

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self) -> None:
        """Boucle principale : une itération par frame."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Traite les événements pygame (fermeture de la fenêtre, touches enfoncées)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Donne la touche au gestionnaire correspondant à l'état courant."""
        state = self.model.state

        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.CIRCUIT_SELECT:
            self.handle_circuit_select_key(key)
        elif state == GameState.RACING:
            self.handle_racing_key(key)
        elif state == GameState.FINISHED:
            self.handle_finished_key(key)

    def handle_menu_key(self, key: int) -> None:
        """Menu principal : Entrée ouvre le choix du circuit, Échap quitte."""
        if key == pygame.K_RETURN:
            self.model.state = GameState.CIRCUIT_SELECT
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_circuit_select_key(self, key: int) -> None:
        """Choix du circuit : haut/bas changent le choix, Entrée lance, Échap revient au menu."""
        if key == pygame.K_UP:
            self.model.select_previous_circuit()
        elif key == pygame.K_DOWN:
            self.model.select_next_circuit()
        elif key == pygame.K_RETURN:
            self.start_race()
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def handle_racing_key(self, key: int) -> None:
        """Course : Échap abandonne la course et revient au choix du circuit."""
        if key == pygame.K_ESCAPE:
            self.model.state = GameState.CIRCUIT_SELECT

    def handle_finished_key(self, key: int) -> None:
        """Fin de course : Entrée relance le même circuit, Échap revient au choix du circuit."""
        if key == pygame.K_RETURN:
            self.start_race()
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.CIRCUIT_SELECT

    def start_race(self) -> None:
        """Annonce le début de la course dans la console, puis la lance."""
        print(RACE_READY_MESSAGE)
        self.model.start_race()

    def update(self) -> None:
        """Pendant la course, lit les touches maintenues et fait avancer le modèle."""
        if self.model.state != GameState.RACING:
            return

        controls = self.input_handler.get_inputs()
        self.model.update(controls)

    def render(self) -> None:
        """Demande à la vue de dessiner l'état du modèle."""
        self.view.draw(self.model)

    def quit(self) -> None:
        """Ferme proprement pygame et quitte le programme."""
        self.running = False
        pygame.quit()
        sys.exit()
