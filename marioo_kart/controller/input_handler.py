"""Gestion des touches du clavier pour les joueurs."""

import pygame


class InputHandler:
    """Lit l'etat du clavier et le traduit en actions pour le joueur 1."""

    def get_inputs(self) -> dict:
        """Retourne les commandes actives (avancer, freiner, gauche, droite)."""
        keys = pygame.key.get_pressed()
        return {
            "accelerate": keys[pygame.K_z] or keys[pygame.K_w] or keys[pygame.K_UP],
            "brake": keys[pygame.K_s] or keys[pygame.K_DOWN],
            "left": keys[pygame.K_q] or keys[pygame.K_a] or keys[pygame.K_LEFT],
            "right": keys[pygame.K_d] or keys[pygame.K_RIGHT],
        }
