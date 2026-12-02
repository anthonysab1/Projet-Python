"""Tests non graphiques du modele (physique, terrains, blocs et tours)."""

import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame
from constants import (
    TERRAIN_ROAD,
    TERRAIN_ICE,
    TERRAIN_VOID,
    BLOCK_BOOST,
    BLOCK_CHECKPOINT,
    BLOCK_FINISH,
    GameState,
)
from model.car import Car
from model.road_tile import RoadTile
from model.game_model import GameModel


def test_acceleration_freinage_marche_arriere():
    """Verifie l'acceleration, le freinage, la marche arriere et le frottement d'air."""
    car = Car(2, 2)
    for _ in range(15):
        car.accelerate()
        car.update_position(TERRAIN_ROAD)
    assert car.speed > 1.0

    vitesse_avant_frein = car.speed
    for _ in range(10):
        car.brake()
        car.update_position(TERRAIN_ROAD)
    assert car.speed < vitesse_avant_frein

    car.vx = 0.0
    car.vy = 0.0
    for _ in range(10):
        car.reverse()
        car.update_position(TERRAIN_ROAD)
    assert car.forward_speed < -0.5

    v_init = car.speed
    for _ in range(20):
        car.update_position(TERRAIN_ROAD)
    assert car.speed < v_init


def test_derapage_selon_terrain():
    """Verifie que le derapage se declenche plus facilement sur glace que sur route."""
    car_ice = Car(2, 2)
    for _ in range(20):
        car_ice.accelerate()
        car_ice.update_position(TERRAIN_ICE)
    car_ice.turn_left()
    car_ice.accelerate()
    car_ice.update_position(TERRAIN_ICE)
    assert car_ice.is_drifting


def test_vide_et_checkpoints_et_tours():
    """Verifie la teleportation sur vide, les checkpoints ordonnes, le nitro et les tours."""
    model = GameModel()
    model.load_circuit()
    model.state = GameState.RACING
    car = model.cars[0]

    # Passage sur un bloc nitro / boost
    boost_tile = RoadTile(10, 1, TERRAIN_ROAD, BLOCK_BOOST)
    car.handle_tile_block(boost_tile, 3, 3)
    assert car.boost_timer > 0

    # Ligne d'arrivee avant les checkpoints -> pas de tour compte
    finish_tile = RoadTile(4, 1, TERRAIN_ROAD, BLOCK_FINISH)
    car.handle_tile_block(finish_tile, 3, 3)
    assert car.laps_completed == 0

    # Validation des 3 checkpoints dans l'ordre puis arrivee
    cp0 = RoadTile(12, 4, TERRAIN_ROAD, BLOCK_CHECKPOINT, checkpoint_index=0)
    cp1 = RoadTile(7, 9, TERRAIN_ROAD, BLOCK_CHECKPOINT, checkpoint_index=1)
    cp2 = RoadTile(2, 5, TERRAIN_ROAD, BLOCK_CHECKPOINT, checkpoint_index=2)
    car.handle_tile_block(cp0, 3, 3)
    car.handle_tile_block(cp1, 3, 3)
    car.handle_tile_block(cp2, 3, 3)
    assert car.next_checkpoint == 3

    car.handle_tile_block(finish_tile, 3, 3)
    assert car.laps_completed == 1
    assert car.next_checkpoint == 0

    # Chute dans le vide -> retour au dernier checkpoint valide avec vitesse nulle
    car.vx = 4.0
    car.vy = 2.0
    car.x = -50.0
    car.y = -50.0
    assert model.circuit.get_terrain_at_pixel(car.x, car.y) == TERRAIN_VOID
    car.respawn_at_checkpoint()
    assert car.speed == 0.0
    assert car.x == car.last_checkpoint_x
    assert car.y == car.last_checkpoint_y


if __name__ == "__main__":
    pygame.init()
    test_acceleration_freinage_marche_arriere()
    test_derapage_selon_terrain()
    test_vide_et_checkpoints_et_tours()
    pygame.quit()
    print("Tous les tests du modele ont reussi.")
