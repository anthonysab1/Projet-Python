<<<<<<< HEAD
"""Representation d'une case du circuit : terrain et bloc eventuel."""
=======
"""Representation d'une case du circuit et de son terrain."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5

import pygame
from constants import (
    TILE_SIZE,
    TERRAIN_ROAD,
    TERRAIN_GRASS,
    TERRAIN_DIRT,
    TERRAIN_ICE,
    TERRAIN_PROPERTIES,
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


class RoadTile:
<<<<<<< HEAD
    """Case de la grille associee a un terrain et a un bloc optionnel."""

    def __init__(
        self,
        col: int,
        row: int,
        terrain_type: str = TERRAIN_ROAD,
        block_type: str = BLOCK_NONE,
        checkpoint_index: int | None = None,
    ):
        self.col = col
        self.row = row
        self.terrain_type = terrain_type
        self.block_type = block_type
        self.checkpoint_index = checkpoint_index
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Genere (et met en cache) la surface Pygame avec le terrain et le bloc."""
=======
    """Case de la grille associee a un type de terrain."""

    def __init__(self, col: int, row: int, terrain_type: str = TERRAIN_ROAD):
        self.col = col
        self.row = row
        self.terrain_type = terrain_type
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Genere (et met en cache) la surface Pygame correspondant au terrain."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite

        props = TERRAIN_PROPERTIES[self.terrain_type]
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(props["color"])
        pygame.draw.rect(surface, props["border"], surface.get_rect(), 1)
<<<<<<< HEAD
=======

        if self.terrain_type == TERRAIN_GRASS:
            pygame.draw.line(surface, (74, 170, 82), (12, 20), (16, 10), 2)
            pygame.draw.line(surface, (74, 170, 82), (44, 48), (48, 38), 2)
        elif self.terrain_type == TERRAIN_DIRT:
            pygame.draw.circle(surface, (105, 68, 38), (18, 20), 3)
            pygame.draw.circle(surface, (158, 108, 66), (46, 44), 3)
        elif self.terrain_type == TERRAIN_ICE:
            pygame.draw.line(surface, (225, 248, 255), (10, 22), (26, 10), 2)
            pygame.draw.line(surface, (225, 248, 255), (34, 52), (52, 36), 2)
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5

        if self.terrain_type == TERRAIN_GRASS:
            pygame.draw.line(surface, (74, 170, 82), (12, 20), (16, 10), 2)
            pygame.draw.line(surface, (74, 170, 82), (44, 48), (48, 38), 2)
        elif self.terrain_type == TERRAIN_DIRT:
            pygame.draw.circle(surface, (105, 68, 38), (18, 20), 3)
            pygame.draw.circle(surface, (158, 108, 66), (46, 44), 3)
        elif self.terrain_type == TERRAIN_ICE:
            pygame.draw.line(surface, (225, 248, 255), (10, 22), (26, 10), 2)
            pygame.draw.line(surface, (225, 248, 255), (34, 52), (52, 36), 2)

        self._draw_block(surface, tile_size)
        self.sprite = surface
        return self.sprite

    def _draw_block(self, surface: pygame.Surface, tile_size: int) -> None:
        """Dessine le motif du bloc par-dessus la texture de terrain."""
        if self.block_type == BLOCK_NONE:
            return

        font = pygame.font.SysFont("Arial", max(14, tile_size // 3), bold=True)
        center = (tile_size // 2, tile_size // 2)

        if self.block_type == BLOCK_FINISH:
            step = tile_size // 4
            for r in range(4):
                for c in range(4):
                    col = (240, 240, 240) if (r + c) % 2 == 0 else (25, 25, 25)
                    pygame.draw.rect(surface, col, (c * step, r * step, step, step))
        elif self.block_type == BLOCK_CHECKPOINT:
            pygame.draw.rect(
                surface, (245, 195, 40), (4, 4, tile_size - 8, tile_size - 8), 3, border_radius=6
            )
            label = "C" if self.checkpoint_index is None else f"C{self.checkpoint_index + 1}"
            txt = font.render(label, True, (255, 230, 120))
            surface.blit(txt, txt.get_rect(center=center))
        elif self.block_type == BLOCK_BOOST:
            pygame.draw.rect(
                surface, (0, 180, 235), (6, 6, tile_size - 12, tile_size - 12), border_radius=8
            )
            mid_y = tile_size // 2
            pygame.draw.lines(
                surface, (230, 250, 255), False, [(16, mid_y - 10), (28, mid_y), (16, mid_y + 10)], 3
            )
            pygame.draw.lines(
                surface, (230, 250, 255), False, [(32, mid_y - 10), (44, mid_y), (32, mid_y + 10)], 3
            )
        elif self.block_type == BLOCK_START_1:
            pygame.draw.rect(
                surface, (220, 60, 60), (6, 6, tile_size - 12, tile_size - 12), 2, border_radius=6
            )
            txt = font.render("1", True, (255, 140, 140))
            surface.blit(txt, txt.get_rect(center=center))
        elif self.block_type == BLOCK_START_2:
            pygame.draw.rect(
                surface, (60, 130, 235), (6, 6, tile_size - 12, tile_size - 12), 2, border_radius=6
            )
            txt = font.render("2", True, (150, 200, 255))
            surface.blit(txt, txt.get_rect(center=center))
