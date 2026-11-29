<<<<<<< HEAD
"""Modele de la voiture : physique 2D, terrains, nitro, checkpoints et tours."""
=======
"""Modele de la voiture : physique 2D, derapage et adaptation aux terrains."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5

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
<<<<<<< HEAD
    BOOST_DURATION_FRAMES,
    BOOST_ACCEL_MULT,
    BOOST_SPEED_BONUS,
=======
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
    CAR_WIDTH,
    CAR_HEIGHT,
    TILE_SIZE,
    TERRAIN_ROAD,
    TERRAIN_PROPERTIES,
<<<<<<< HEAD
    BLOCK_BOOST,
    BLOCK_CHECKPOINT,
    BLOCK_FINISH,
=======
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
)


class Car:
<<<<<<< HEAD
    """Represente une voiture avec sa physique et sa progression dans la course."""
=======
    """Represente une voiture dont le derapage depend du terrain sous les roues."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5

    def __init__(
        self,
        start_col: int,
        start_row: int,
        player_id: int = 1,
        color: tuple[int, int, int] = (220, 48, 48),
        start_angle: float = 0.0,
    ):
        self.player_id = player_id
        self.color = color
        self.x = float(start_col * TILE_SIZE + TILE_SIZE // 2)
        self.y = float(start_row * TILE_SIZE + TILE_SIZE // 2)
<<<<<<< HEAD
        self.last_checkpoint_x = self.x
        self.last_checkpoint_y = self.y
=======
        self.last_safe_x = self.x
        self.last_safe_y = self.y
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
        self.vx = 0.0
        self.vy = 0.0
        self.speed = 0.0
        self.forward_speed = 0.0
<<<<<<< HEAD
        self.angle = start_angle
        self.is_drifting = False
        self.boost_timer = 0
        self.current_terrain = TERRAIN_ROAD
        self.next_checkpoint = 0
        self.laps_completed = 0
        self.finished = False
=======
        self.angle = 0.0
        self.is_drifting = False
        self.current_terrain = TERRAIN_ROAD
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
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

<<<<<<< HEAD
    def activate_boost(self) -> None:
        """Declenche un bonus nitro temporaire."""
        self.boost_timer = BOOST_DURATION_FRAMES

    def respawn_at_checkpoint(self) -> None:
        """Teleporte la voiture au dernier point de passage avec une vitesse nulle."""
        self.x = self.last_checkpoint_x
        self.y = self.last_checkpoint_y
        self.vx = 0.0
        self.vy = 0.0
        self.speed = 0.0
        self.forward_speed = 0.0
        self.is_drifting = False
        self.boost_timer = 0

    def handle_tile_block(self, tile, num_checkpoints: int, total_laps: int) -> None:
        """Applique l'effet du bloc sur lequel passe la voiture."""
        if tile is None:
            return

        if tile.block_type == BLOCK_BOOST:
            self.activate_boost()
        elif tile.block_type == BLOCK_CHECKPOINT:
            if tile.checkpoint_index == self.next_checkpoint:
                self.next_checkpoint += 1
                self.last_checkpoint_x = float(tile.col * TILE_SIZE + TILE_SIZE // 2)
                self.last_checkpoint_y = float(tile.row * TILE_SIZE + TILE_SIZE // 2)
        elif tile.block_type == BLOCK_FINISH:
            if self.next_checkpoint >= num_checkpoints:
                self.laps_completed += 1
                self.next_checkpoint = 0
                self.last_checkpoint_x = float(tile.col * TILE_SIZE + TILE_SIZE // 2)
                self.last_checkpoint_y = float(tile.row * TILE_SIZE + TILE_SIZE // 2)
                if self.laps_completed >= total_laps:
                    self.finished = True

    def update_position(self, terrain_type: str = TERRAIN_ROAD) -> None:
        """Met a jour l'angle, le vecteur vitesse, le derapage et la position."""
        self.current_terrain = terrain_type
        props = TERRAIN_PROPERTIES[terrain_type]
        traction = props["traction"]
        drift_threshold = props["drift_threshold"]
        drift_friction = props["drift_friction"]

=======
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

>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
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

<<<<<<< HEAD
        max_speed = CAR_MAX_SPEED
        accel_mult = 1.0
        if self.boost_timer > 0:
            self.boost_timer -= 1
            max_speed += BOOST_SPEED_BONUS
            accel_mult = BOOST_ACCEL_MULT
            v_forward = max(v_forward, CAR_MAX_SPEED * 0.85)

        if self.accel_input > 0:
            v_forward = min(v_forward + CAR_ACCELERATION * traction * accel_mult, max_speed)
=======
        # La traction du terrain module l'acceleration et le freinage
        if self.accel_input > 0:
            v_forward = min(v_forward + CAR_ACCELERATION * traction, CAR_MAX_SPEED)
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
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

<<<<<<< HEAD
=======
        # Frottements de l'air
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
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
<<<<<<< HEAD
        pygame.draw.rect(surf, self.color, (0, 2, CAR_WIDTH, CAR_HEIGHT - 4), border_radius=6)
=======
        pygame.draw.rect(surf, (220, 40, 40), (0, 2, CAR_WIDTH, CAR_HEIGHT - 4), border_radius=6)
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
        pygame.draw.rect(surf, (180, 230, 255), (CAR_WIDTH - 14, 5, 8, CAR_HEIGHT - 10), border_radius=2)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Retourne le sprite tourne selon l'angle et son rectangle centre."""
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
