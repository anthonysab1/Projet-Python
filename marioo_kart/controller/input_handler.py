"""Gestion des touches du clavier pour les deux joueurs sur un meme clavier."""

import pygame


class InputHandler:
    """Traduit l'etat du clavier en commandes pour le joueur 1 et le joueur 2."""

    def get_inputs(self, player_id: int) -> dict:
        """Retourne les commandes actives du joueur demande (1 ou 2)."""
        keys = pygame.key.get_pressed()
        if player_id == 1:
            return {
                "accelerate": keys[pygame.K_z] or keys[pygame.K_w],
                "brake": keys[pygame.K_s],
                "left": keys[pygame.K_q] or keys[pygame.K_a],
                "right": keys[pygame.K_d],
            }
        return {
            "accelerate": keys[pygame.K_UP],
            "brake": keys[pygame.K_DOWN],
            "left": keys[pygame.K_LEFT],
            "right": keys[pygame.K_RIGHT],
        }
