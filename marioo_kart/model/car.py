"""Modele de la voiture : physique 2D, derapage et adaptation aux terrains."""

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
    NORMAL_LATERAL_GRIP,
    DRIFT_LATERAL_GRIP,
    CAR_WIDTH,
    CAR_HEIGHT,
    TILE_SIZE,
    TERRAIN_ROAD,
    TERRAIN_PROPERTIES,
)


class Car:
    """Represente une voiture dont le derapage depend du terrain sous les roues."""

    def __init__(self, start_col: int, start_row: int):
        self.x = float(start_col * TILE_SIZE + TILE_SIZE // 2)
        self.y = float(start_row * TILE_SIZE + TILE_SIZE // 2)
        self.last_safe_x = self.x
        self.last_safe_y = self.y
        self.vx = 0.0
        self.vy = 0.0
        self.speed = 0.0
        self.forward_speed = 0.0
        self.angle = 0.0
        self.is_drifting = False
        self.current_terrain = TERRAIN_ROAD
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

    def respawn_at_checkpoint(self) -> None:
        """Replace la voiture a sa position de depart avec une vitesse nulle."""
        self.x = self.last_safe_x
        self.y = self.last_safe_y
        self.vx = 0.0
        self.vy = 0.0
        self.speed = 0.0
        self.forward_speed = 0.0
        self.is_drifting = False

    def update_position(self, terrain_type: str = TERRAIN_ROAD) -> None:
        """Met a jour la position et le derapage selon les proprietes du terrain."""
        self.current_terrain = terrain_type
        props = TERRAIN_PROPERTIES[terrain_type]
        traction = props["traction"]
        drift_threshold = props["drift_threshold"]
        drift_friction = props["drift_friction"]

        rad = math.radians(self.angle)
        fx = math.cos(rad)
        fy = -math.sin(rad)

        v_forward = self.vx * fx + self.vy * fy
        if abs(v_forward) > 0.15 and self.steer_input != 0:
            direction = 1.0 if v_forward >= 0 else -1.0
            self.angle += self.steer_input * CAR_TURN_SPEED * direction

        rad = math.radians(self.angle)
        fx = math.cos(rad)
        fy = -math.sin(rad)
        lx = -fy
        ly = fx

        v_forward = self.vx * fx + self.vy * fy
        v_lateral = self.vx * lx + self.vy * ly

        # La traction du terrain module l'acceleration et le freinage
        if self.accel_input > 0:
            v_forward = min(v_forward + CAR_ACCELERATION * traction, CAR_MAX_SPEED)
        elif self.accel_input < 0:
            if v_forward > 0.15:
                v_forward = max(0.0, v_forward - CAR_BRAKE_FORCE * traction)
            else:
                v_forward = max(
                    v_forward - CAR_REVERSE_ACCEL * traction, CAR_MAX_REVERSE_SPEED
                )

        total_speed = math.hypot(v_forward, v_lateral)
        slip_ratio = abs(v_lateral) / total_speed if total_speed > 0.5 else 0.0
        self.is_drifting = total_speed > 1.2 and slip_ratio > drift_threshold

        if self.is_drifting:
            v_lateral *= DRIFT_LATERAL_GRIP
            v_forward *= drift_friction
        else:
            v_lateral *= NORMAL_LATERAL_GRIP

        # Frottements de l'air
        v_forward *= AIR_FRICTION
        v_lateral *= AIR_FRICTION

        self.vx = v_forward * fx + v_lateral * lx
        self.vy = v_forward * fy + v_lateral * ly

        if math.hypot(self.vx, self.vy) < 0.03 and self.accel_input == 0:
            self.vx = 0.0
            self.vy = 0.0

        self.x += self.vx
        self.y += self.vy
        self.forward_speed = v_forward
        self.speed = math.hypot(self.vx, self.vy)

        self.accel_input = 0.0
        self.steer_input = 0.0

    def build_sprite(self) -> pygame.Surface:
        """Dessine une voiture vue de dessus orientee vers la droite (0 deg)."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (220, 40, 40), (0, 2, CAR_WIDTH, CAR_HEIGHT - 4), border_radius=6)
        pygame.draw.rect(surf, (180, 230, 255), (CAR_WIDTH - 14, 5, 8, CAR_HEIGHT - 10), border_radius=2)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Retourne le sprite tourne selon l'angle et son rectangle centre."""
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
