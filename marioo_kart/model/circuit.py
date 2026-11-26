"""Modele du circuit represente sous forme de grille 2D de cases."""

from model.road_tile import RoadTile
from constants import TILE_SIZE


class Circuit:
    """Contient la grille de cases et permet de retrouver une case par coordonnees."""

    def __init__(self, grid: list[list[RoadTile]]):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Retourne la case aux indices (col, row), ou None si hors limites."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Retourne la case correspondant a une position en pixels."""
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def pixel_width(self) -> int:
        """Largeur totale du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Hauteur totale du circuit en pixels."""
        return self.rows * TILE_SIZE
