<<<<<<< HEAD
"""Constantes globales du jeu : fenetre, physique, terrains, blocs et couleurs."""
=======
"""Constantes globales du jeu : fenetre, physique, terrains et couleurs."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5

WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

# Physique de la voiture
CAR_ACCELERATION = 0.26
CAR_BRAKE_FORCE = 0.36
CAR_REVERSE_ACCEL = 0.16
CAR_MAX_SPEED = 6.8
CAR_MAX_REVERSE_SPEED = -2.8
CAR_TURN_SPEED = 3.8
AIR_FRICTION = 0.988
NORMAL_LATERAL_GRIP = 0.65
DRIFT_LATERAL_GRIP = 0.94
CAR_WIDTH = 42
CAR_HEIGHT = 24

<<<<<<< HEAD
# Parametres nitro / boost et course
BOOST_DURATION_FRAMES = 45
BOOST_ACCEL_MULT = 1.65
BOOST_SPEED_BONUS = 2.6
DEFAULT_LAPS = 3

=======
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
# Types de terrains
TERRAIN_ROAD = "road"
TERRAIN_GRASS = "grass"
TERRAIN_DIRT = "dirt"
TERRAIN_ICE = "ice"
TERRAIN_VOID = "void"

<<<<<<< HEAD
# Types de blocs
BLOCK_NONE = "none"
BLOCK_START_1 = "start_1"
BLOCK_START_2 = "start_2"
BLOCK_CHECKPOINT = "checkpoint"
BLOCK_FINISH = "finish"
BLOCK_BOOST = "boost"

=======
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
# Proprietes physiques et visuelles par terrain
TERRAIN_PROPERTIES = {
    TERRAIN_ROAD: {
        "name": "Route",
        "traction": 1.0,
        "drift_threshold": 0.42,
        "drift_friction": 0.955,
        "color": (78, 82, 92),
        "border": (62, 66, 75),
    },
    TERRAIN_GRASS: {
        "name": "Herbe",
        "traction": 0.72,
        "drift_threshold": 0.22,
        "drift_friction": 0.965,
        "color": (56, 138, 62),
        "border": (44, 115, 50),
    },
    TERRAIN_DIRT: {
        "name": "Terre",
        "traction": 0.70,
        "drift_threshold": 0.13,
        "drift_friction": 0.980,
        "color": (138, 92, 54),
        "border": (112, 72, 42),
    },
    TERRAIN_ICE: {
        "name": "Glace",
        "traction": 0.38,
        "drift_threshold": 0.03,
        "drift_friction": 0.997,
        "color": (165, 222, 245),
        "border": (135, 198, 226),
    },
    TERRAIN_VOID: {
        "name": "Vide",
        "traction": 0.0,
        "drift_threshold": 0.0,
        "drift_friction": 1.0,
        "color": (16, 16, 24),
        "border": (28, 28, 40),
    },
}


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
