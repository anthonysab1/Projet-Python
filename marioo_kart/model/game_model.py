"""Modele principal du jeu : parcours Prairie, terrains, blocs et tours."""

from constants import GameState, TERRAIN_VOID
from model.car import Car
from model.circuit import Circuit


PRAIRIE_LAYOUT = [
    "vvvvvvvvvvvvvvvv",
    "vh.1L.....B...hv",
    "vh.2L.........hv",
    "vh..hhhhhh....hv",
    "vh..htttth..PPhv",
    "vhRRhtggth....hv",
    "vh..htggth....hv",
    "vh..htttth....hv",
    "vh..hhhhhh....hv",
    "vh.....Q.B....hv",
    "vh.....Q......hv",
    "vvvvvvvvvvvvvvvv",
]


class GameModel:
    """Centralise les donnees du jeu et leur mise a jour a chaque frame."""

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: Car | None = None

    def load_circuit(self) -> None:
        """Charge le circuit Prairie Classique et place la voiture au depart."""
        self.circuit = Circuit.from_layout("Prairie Classique", PRAIRIE_LAYOUT, laps=3, start_angle=0.0)
        self.spawn_car()

    def spawn_car(self) -> None:
        """Instancie la voiture sur la case de depart 1."""
        if self.circuit is None:
            return
        start_col, start_row = self.circuit.start_positions.get(1, (3, 1))
        self.car = Car(start_col, start_row, start_angle=self.circuit.start_angle)

    def update(self) -> None:
        """Met a jour la voiture, les effets de terrain, les blocs et les tours."""
        if self.state != GameState.RACING or self.circuit is None or self.car is None:
            return

        terrain = self.circuit.get_terrain_at_pixel(self.car.x, self.car.y)
        if terrain == TERRAIN_VOID:
            self.car.respawn_at_checkpoint()
            return

        self.car.update_position(terrain)
        tile = self.circuit.get_tile_at_pixel(self.car.x, self.car.y)
        self.car.handle_tile_block(tile, self.circuit.num_checkpoints, self.circuit.laps)
        if self.car.finished:
            self.state = GameState.MENU
