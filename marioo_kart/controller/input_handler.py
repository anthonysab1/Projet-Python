"""Gestion des touches du clavier pour les joueurs."""

import pygame


MAPPING = {
    pygame.K_UP: "accelerate",
    pygame.K_DOWN: "brake",
}


class InputHandler:
    """Lit l'etat du clavier et le traduit en actions de jeu."""

    def __init__(self):
        self.mapping = MAPPING

    def get_inputs(self) -> dict:
        """Retourne un dictionnaire indiquant quelles actions sont actives."""
        keys = pygame.key.get_pressed()
        actions = {action: False for action in self.mapping.values()}

        for key, action in self.mapping.items():
            if keys[key]:
                actions[action] = True

        return actions
