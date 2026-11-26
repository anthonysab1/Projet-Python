"""Constantes globales du jeu (fenetre, grille, physique voiture et couleurs)."""

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

# Physique de la voiture
CAR_ACCELERATION = 0.25
CAR_BRAKE_FORCE = 0.35
CAR_REVERSE_ACCEL = 0.16
CAR_MAX_SPEED = 6.5
CAR_MAX_REVERSE_SPEED = -2.8
CAR_TURN_SPEED = 3.5
AIR_FRICTION = 0.985
CAR_WIDTH = 42
CAR_HEIGHT = 24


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
