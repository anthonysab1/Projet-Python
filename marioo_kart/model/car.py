"""Modele de la voiture : deplacement 2D, orientation et frottements de l'air."""

import math
import pygame
from constants import (
    CAR_ACCELERATION,
    CAR_BRAKE_FORCE,
    CAR_REVERSE_ACCEL,
    CAR_MAX_SPEED,
    CAR_MAX_REVERSE_SPEED,
    CAR_TURN_SPEED,
    AIR_FRICTION,
    CAR_WIDTH,
    CAR_HEIGHT,
    TILE_SIZE,
)


class Car:
    """Represente une voiture avec une position, une vitesse et un angle en degres."""

    def __init__(self, start_col: int, start_row: int):
        self.x = float(start_col * TILE_SIZE + TILE_SIZE // 2)
        self.y = float(start_row * TILE_SIZE + TILE_SIZE // 2)
        self.speed = 0.0
        # 0 deg = vers la droite ; augmenter l'angle fait tourner a gauche (trigo)
        self.angle = 0.0
        self.accel_input = 0.0
        self.steer_input = 0.0
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        """Active l'acceleration vers l'avant pour cette frame."""
        self.accel_input = 1.0

    def brake(self) -> None:
        """Active le freinage pour cette frame."""
        self.accel_input = -1.0

    def reverse(self) -> None:
        """Active la marche arriere pour cette frame."""
        self.accel_input = -1.0

    def turn_left(self) -> None:
        """Demande un braquage vers la gauche."""
        self.steer_input += 1.0

    def turn_right(self) -> None:
        """Demande un braquage vers la droite."""
        self.steer_input -= 1.0

    def update_position(self) -> None:
        """Met a jour l'angle, la vitesse (avec frottements) et la position 2D."""
        if self.accel_input > 0:
            self.speed = min(self.speed + CAR_ACCELERATION, CAR_MAX_SPEED)
        elif self.accel_input < 0:
            if self.speed > 0.1:
                self.speed = max(0.0, self.speed - CAR_BRAKE_FORCE)
            else:
                self.speed = max(self.speed - CAR_REVERSE_ACCEL, CAR_MAX_REVERSE_SPEED)

        # Frottements avec l'air quand la voiture roule
        self.speed *= AIR_FRICTION
        if abs(self.speed) < 0.02 and self.accel_input == 0:
            self.speed = 0.0

        # La voiture ne pivote que lorsqu'elle se deplace, et s'inverse en marche arriere
        if abs(self.speed) > 0.15 and self.steer_input != 0:
            direction = 1.0 if self.speed >= 0 else -1.0
            self.angle += self.steer_input * CAR_TURN_SPEED * direction

        rad = math.radians(self.angle)
        self.x += self.speed * math.cos(rad)
        self.y -= self.speed * math.sin(rad)

        self.accel_input = 0.0
        self.steer_input = 0.0

    def build_sprite(self) -> pygame.Surface:
        """Dessine une voiture vue de dessus orientee vers la droite (0 deg)."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (220, 40, 40), (0, 2, CAR_WIDTH, CAR_HEIGHT - 4), border_radius=6)
        # Pare-brise a l'avant (cote droit du sprite) pour voir le sens de la voiture
        pygame.draw.rect(surf, (180, 230, 255), (CAR_WIDTH - 14, 5, 8, CAR_HEIGHT - 10), border_radius=2)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Retourne le sprite tourne selon l'angle et son rectangle centre."""
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
