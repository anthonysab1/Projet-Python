"""Point d'entree principal du jeu de course 2D."""

import pygame
from controller.game_controller import GameController


def main():
    """Initialise Pygame, lance la boucle du jeu puis ferme proprement."""
    pygame.init()
    pygame.display.set_caption("Projet Python - Jeu de course 2D")

    controller = GameController()
    controller.run()

    pygame.quit()


if __name__ == "__main__":
    main()
