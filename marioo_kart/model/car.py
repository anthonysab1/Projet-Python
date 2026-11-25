"""Modele de la voiture : position, vitesse et affichage du sprite."""

import pygame
from constants import (
    CAR_ACCELERATION,
    CAR_BRAKE_FORCE,
    CAR_MAX_SPEED,
    CAR_MAX_REVERSE_SPEED,
    CAR_WIDTH,
    CAR_HEIGHT,
    TILE_SIZE,
)


class Car:
    """Represente une voiture sur le circuit."""

    def __init__(self, start_col: int, start_row: int):
        self.x = float(start_col * TILE_SIZE + TILE_SIZE // 2)
        self.y = float(start_row * TILE_SIZE + TILE_SIZE // 2)
        self.speed = 0.0
        self.angle = 0.0
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        """Augmente la vitesse vers l'avant jusqu'a la limite maximale."""
        self.speed = min(self.speed + CAR_ACCELERATION, CAR_MAX_SPEED)

    def brake(self) -> None:
        """Freine progressivement quand la voiture avance."""
        self.speed = max(0.0, self.speed - CAR_BRAKE_FORCE)

    def reverse(self) -> None:
        """Accelere en marche arriere jusqu'a la vitesse maximale arriere."""
        self.speed = max(self.speed - CAR_ACCELERATION, CAR_MAX_REVERSE_SPEED)

    def update_position(self) -> None:
        """Met a jour la position de la voiture pour une frame."""
        self.y -= self.speed

    def build_sprite(self) -> pygame.Surface:
        """Construit l'image rectangulaire de la voiture."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (220, 40, 40), (0, 0, CAR_WIDTH, CAR_HEIGHT), border_radius=5)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Retourne le sprite tourne selon l'angle et son rectangle centre."""
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
