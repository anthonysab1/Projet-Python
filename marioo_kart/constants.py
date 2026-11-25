"""Constantes globales du jeu (fenetre, grille, voiture et couleurs)."""

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCELERATION = 0.2
CAR_BRAKE_FORCE = 0.3
CAR_MAX_SPEED = 6.0
CAR_MAX_REVERSE_SPEED = -2.5
CAR_WIDTH = 26
CAR_HEIGHT = 44


class GameState:
    """Etats possibles de l'automate du jeu."""

    MENU = "menu"
    RACING = "racing"


# Couleurs interface
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
