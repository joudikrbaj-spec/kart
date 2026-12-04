# Kart-Engine v2.3
"""Lecture du clavier : traduit les touches maintenues en commandes pour chaque joueur."""
import pygame

from model.car import CarControls

# Une entrée par joueur : action -> touches possibles.
PLAYER_MAPPINGS = [
    {   # Joueur 1
        "accelerate": (pygame.K_z, pygame.K_w),
        "brake": (pygame.K_s,),
        "left": (pygame.K_q, pygame.K_a),
        "right": (pygame.K_d,),
    },
    {   # Joueur 2
        "accelerate": (pygame.K_UP,),
        "brake": (pygame.K_DOWN,),
        "left": (pygame.K_LEFT,),
        "right": (pygame.K_RIGHT,),
    },
]


class InputHandler:
    """Lit l'état du clavier et le convertit en objets CarControls."""

    def __init__(self):
        self.mappings = PLAYER_MAPPINGS

    def get_inputs(self) -> list[CarControls]:
        """Renvoie les commandes de chaque joueur (dans l'ordre joueur 1, joueur 2)."""
        keys = pygame.key.get_pressed()
        return [
            CarControls(**{action: any(keys[key] for key in action_keys)
                           for action, action_keys in mapping.items()})
            for mapping in self.mappings
        ]
