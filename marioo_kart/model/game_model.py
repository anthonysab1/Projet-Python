"""Modele principal : carte de test pour verifier le drift sur chaque terrain."""

from constants import GameState, TERRAIN_VOID
from model.car import Car
from model.circuit import Circuit


# Carte de test avec une ligne de glace (g), une de terre (t), une d'herbe (h) et du vide (v)
TEST_DRIFT_LAYOUT = [
    "vvvvvvvvvvvvvvvv",
    "v..............v",
    "v..............v",
    "v..gggggggggg..v",
    "v..............v",
    "v..tttttttttt..v",
    "v..............v",
    "v..hhhhhhhhhh..v",
    "v..............v",
    "v....vvvvvv....v",
    "v..............v",
    "vvvvvvvvvvvvvvvv",
]


class GameModel:
    """Centralise les donnees du jeu pour tester la physique sur les 5 terrains."""

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: Car | None = None

    def load_circuit(self) -> None:
        """Charge la carte de test du drift et place la voiture au depart."""
        self.circuit = Circuit.from_layout("Test Terrains & Drift", TEST_DRIFT_LAYOUT)
        self.spawn_car()

    def spawn_car(self) -> None:
        """Place la voiture sur la route en haut de la zone de test."""
        self.car = Car(3, 2)

    def update(self) -> None:
        """Met a jour la voiture selon le terrain sous ses roues."""
        if self.state != GameState.RACING or self.circuit is None or self.car is None:
            return

        terrain = self.circuit.get_terrain_at_pixel(self.car.x, self.car.y)
        if terrain == TERRAIN_VOID:
            self.car.respawn_at_checkpoint()
        else:
            self.car.update_position(terrain)
