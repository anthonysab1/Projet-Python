"""Representation d'une case du circuit et de son terrain."""

import pygame
from constants import (
    TILE_SIZE,
    TERRAIN_ROAD,
    TERRAIN_GRASS,
    TERRAIN_DIRT,
    TERRAIN_ICE,
    TERRAIN_PROPERTIES,
)


class RoadTile:
    """Case de la grille associee a un type de terrain."""

    def __init__(self, col: int, row: int, terrain_type: str = TERRAIN_ROAD):
        self.col = col
        self.row = row
        self.terrain_type = terrain_type
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Genere (et met en cache) la surface Pygame correspondant au terrain."""
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite

        props = TERRAIN_PROPERTIES[self.terrain_type]
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(props["color"])
        pygame.draw.rect(surface, props["border"], surface.get_rect(), 1)

        if self.terrain_type == TERRAIN_GRASS:
            pygame.draw.line(surface, (74, 170, 82), (12, 20), (16, 10), 2)
            pygame.draw.line(surface, (74, 170, 82), (44, 48), (48, 38), 2)
        elif self.terrain_type == TERRAIN_DIRT:
            pygame.draw.circle(surface, (105, 68, 38), (18, 20), 3)
            pygame.draw.circle(surface, (158, 108, 66), (46, 44), 3)
        elif self.terrain_type == TERRAIN_ICE:
            pygame.draw.line(surface, (225, 248, 255), (10, 22), (26, 10), 2)
            pygame.draw.line(surface, (225, 248, 255), (34, 52), (52, 36), 2)

        self.sprite = surface
        return self.sprite
