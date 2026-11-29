<<<<<<< HEAD
"""Modele du circuit : grille 2D, depart, points de passage et ligne d'arrivee."""
=======
"""Modele du circuit : grille 2D de terrains pour tester la physique."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5

from model.road_tile import RoadTile
from constants import (
    TILE_SIZE,
<<<<<<< HEAD
    DEFAULT_LAPS,
=======
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
    TERRAIN_ROAD,
    TERRAIN_GRASS,
    TERRAIN_DIRT,
    TERRAIN_ICE,
    TERRAIN_VOID,
<<<<<<< HEAD
    BLOCK_NONE,
    BLOCK_START_1,
    BLOCK_START_2,
    BLOCK_CHECKPOINT,
    BLOCK_FINISH,
    BLOCK_BOOST,
=======
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
)


CHAR_TO_TERRAIN = {
    ".": TERRAIN_ROAD,
    "h": TERRAIN_GRASS,
    "t": TERRAIN_DIRT,
    "g": TERRAIN_ICE,
    "v": TERRAIN_VOID,
}
<<<<<<< HEAD

CHECKPOINT_CHARS = {"P": 0, "Q": 1, "R": 2, "S": 3}


class Circuit:
    """Represente le circuit avec ses cases, ses departs et ses checkpoints."""

    def __init__(
        self,
        name: str,
        grid: list[list[RoadTile]],
        laps: int = DEFAULT_LAPS,
        start_angle: float = 0.0,
    ):
=======


class Circuit:
    """Contient la grille de cases et fournit le terrain sous les voitures."""

    def __init__(self, name: str, grid: list[list[RoadTile]]):
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
        self.name = name
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        self.laps = laps
        self.start_angle = start_angle
        self.start_positions: dict[int, tuple[int, int]] = {}
        self.num_checkpoints = 0
        self._scan_blocks()

    def _scan_blocks(self) -> None:
        """Repere les positions de depart et compte les points de passage."""
        cp_indices = set()
        for row_idx, row in enumerate(self.grid):
            for col_idx, tile in enumerate(row):
                if tile.block_type == BLOCK_START_1:
                    self.start_positions[1] = (col_idx, row_idx)
                elif tile.block_type == BLOCK_START_2:
                    self.start_positions[2] = (col_idx, row_idx)
                elif tile.block_type == BLOCK_CHECKPOINT and tile.checkpoint_index is not None:
                    cp_indices.add(tile.checkpoint_index)
        self.num_checkpoints = len(cp_indices)

    @classmethod
    def from_layout(
        cls, name: str, layout: list[str], laps: int = DEFAULT_LAPS, start_angle: float = 0.0
    ):
        """Construit un Circuit a partir d'une liste de chaines de caracteres."""
        grid = []
        for row_idx, line in enumerate(layout):
            row_tiles = []
            for col_idx, ch in enumerate(line):
                terrain = CHAR_TO_TERRAIN.get(ch, TERRAIN_ROAD)
                block = BLOCK_NONE
                cp_idx = None

                if ch == "1":
                    block = BLOCK_START_1
                elif ch == "2":
                    block = BLOCK_START_2
                elif ch == "L":
                    block = BLOCK_FINISH
                elif ch == "B":
                    block = BLOCK_BOOST
                elif ch in CHECKPOINT_CHARS:
                    block = BLOCK_CHECKPOINT
                    cp_idx = CHECKPOINT_CHARS[ch]

                row_tiles.append(
                    RoadTile(
                        col=col_idx,
                        row=row_idx,
                        terrain_type=terrain,
                        block_type=block,
                        checkpoint_index=cp_idx,
                    )
                )
            grid.append(row_tiles)
        return cls(name=name, grid=grid, laps=laps, start_angle=start_angle)

    @classmethod
    def from_layout(cls, name: str, layout: list[str]):
        """Construit un Circuit a partir d'une carte texte de terrains."""
        grid = []
        for row_idx, line in enumerate(layout):
            row_tiles = []
            for col_idx, ch in enumerate(line):
                terrain = CHAR_TO_TERRAIN.get(ch, TERRAIN_ROAD)
                row_tiles.append(RoadTile(col=col_idx, row=row_idx, terrain_type=terrain))
            grid.append(row_tiles)
        return cls(name=name, grid=grid)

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

    def get_terrain_at_pixel(self, px: float, py: float) -> str:
        """Retourne le type de terrain a la position (px, py) ; hors carte = vide."""
        tile = self.get_tile_at_pixel(px, py)
        if tile is None:
            return TERRAIN_VOID
        return tile.terrain_type

    def pixel_width(self) -> int:
        """Largeur totale du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Hauteur totale du circuit en pixels."""
        return self.rows * TILE_SIZE
