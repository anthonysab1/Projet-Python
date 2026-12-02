<<<<<<< HEAD
"""Modele principal du jeu : gestion 2 joueurs, collisions, chrono et vainqueur."""

import math
from constants import GameState, TERRAIN_VOID, COLOR_P1, COLOR_P2, CAR_COLLISION_RADIUS
=======
"""Modele principal du jeu : gestion de la course 2 joueurs et du vainqueur."""

from constants import GameState, TERRAIN_VOID, COLOR_P1, COLOR_P2
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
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
<<<<<<< HEAD
    """Centralise les donnees du jeu pour 2 joueurs, collisions et chrono."""
=======
    """Centralise les donnees du jeu pour 2 joueurs et leur mise a jour."""
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3

    def __init__(self):
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.cars: list[Car] = []
        self.winner: int | None = None
<<<<<<< HEAD
        self.race_frames = 0
=======
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3

    def load_circuit(self) -> None:
        """Charge le circuit Prairie Classique et place les deux voitures."""
        self.circuit = Circuit.from_layout("Prairie Classique", PRAIRIE_LAYOUT, laps=3, start_angle=0.0)
        self.winner = None
<<<<<<< HEAD
        self.race_frames = 0
=======
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
        self.spawn_cars()

    def spawn_cars(self) -> None:
        """Instancie les deux voitures sur leurs blocs de depart respectifs."""
        if self.circuit is None:
            return
        pos1 = self.circuit.start_positions.get(1, (3, 1))
        pos2 = self.circuit.start_positions.get(2, (3, 2))
        self.cars = [
            Car(pos1[0], pos1[1], player_id=1, color=COLOR_P1, start_angle=self.circuit.start_angle),
            Car(pos2[0], pos2[1], player_id=2, color=COLOR_P2, start_angle=self.circuit.start_angle),
        ]
<<<<<<< HEAD

    def _resolve_car_collisions(self) -> None:
        """Ecarte doucement deux voitures si elles se touchent."""
        if len(self.cars) < 2:
            return
        c1, c2 = self.cars[0], self.cars[1]
        dx = c2.x - c1.x
        dy = c2.y - c1.y
        dist = math.hypot(dx, dy)
        min_dist = CAR_COLLISION_RADIUS * 2

        if 0 < dist < min_dist:
            nx = dx / dist
            ny = dy / dist
            overlap = (min_dist - dist) * 0.5
            c1.x -= nx * overlap
            c1.y -= ny * overlap
            c2.x += nx * overlap
            c2.y += ny * overlap
            c1.vx -= nx * 0.6
            c1.vy -= ny * 0.6
            c2.vx += nx * 0.6
            c2.vy += ny * 0.6

    def update(self) -> None:
        """Met a jour les voitures, les collisions, les blocs et la fin de course."""
        if self.state != GameState.RACING or self.circuit is None:
            return

        self.race_frames += 1

        for car in self.cars:
            terrain = self.circuit.get_terrain_at_pixel(car.x, car.y)
            if terrain == TERRAIN_VOID:
                car.respawn_at_checkpoint()
                continue

=======

    def update(self) -> None:
        """Met a jour les deux voitures et detecte la fin de course."""
        if self.state != GameState.RACING or self.circuit is None:
            return

        for car in self.cars:
            terrain = self.circuit.get_terrain_at_pixel(car.x, car.y)
            if terrain == TERRAIN_VOID:
                car.respawn_at_checkpoint()
                continue

>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
            car.update_position(terrain)
            tile = self.circuit.get_tile_at_pixel(car.x, car.y)
            car.handle_tile_block(tile, self.circuit.num_checkpoints, self.circuit.laps)

            if car.finished and self.winner is None:
                self.winner = car.player_id
                self.state = GameState.FINISHED
<<<<<<< HEAD

        self._resolve_car_collisions()
=======
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
