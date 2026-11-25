"""Modele principal du jeu : etat courant, circuit et voiture."""

from constants import GameState, GRID_ROWS, GRID_COLS
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile


class GameModel:
    """Centralise les donnees du jeu et leur mise a jour a chaque frame."""

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: Car | None = None

    def load_circuit(self) -> None:
        """Cree la grille du circuit et place la voiture au depart."""
        grid = [
            [RoadTile(col=col_idx, row=row_idx) for col_idx in range(GRID_COLS)]
            for row_idx in range(GRID_ROWS)
        ]
        self.circuit = Circuit(grid=grid)
        self.spawn_car()

    def spawn_car(self) -> None:
        """Instancie la voiture a sa position de depart."""
        self.car = Car(7, 5)

    def update(self) -> None:
        """Met a jour les elements du jeu pendant la course."""
        if self.state != GameState.RACING or self.circuit is None or self.car is None:
            return
        self.car.update_position()
