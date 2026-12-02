"""Controleur principal : boucle de jeu 2 joueurs, pause et fin de course."""

import sys
import pygame
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, GameState
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:
    """Fait le lien entre le modele, la vue et les entrees des deux joueurs."""

    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self) -> None:
        """Boucle principale du jeu cadensee a FPS images par seconde."""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(FPS)

    def handle_events(self) -> None:
        """Traite les evenements ponctuels (fermeture fenetre, appuis de touches)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Redirige l'appui d'une touche selon l'etat de l'automate."""
        state = self.model.state
        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.RACING:
            if key == pygame.K_ESCAPE:
                self.model.state = GameState.PAUSED
        elif state == GameState.PAUSED:
            self.handle_pause_key(key)
        elif state == GameState.FINISHED:
            self.handle_finished_key(key)

    def handle_menu_key(self, key: int) -> None:
        """Gere les touches dans le menu principal."""
        if key == pygame.K_RETURN:
            self.model.load_circuit()
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_pause_key(self, key: int) -> None:
        """Gere les touches dans le menu de pause."""
        if key in (pygame.K_ESCAPE, pygame.K_RETURN):
            self.model.state = GameState.RACING
        elif key == pygame.K_r:
            self.model.load_circuit()
            self.model.state = GameState.RACING
        elif key == pygame.K_m:
            self.model.state = GameState.MENU

    def handle_finished_key(self, key: int) -> None:
        """Gere les touches sur l'ecran de victoire."""
        if key == pygame.K_RETURN:
            self.model.load_circuit()
            self.model.state = GameState.RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU

    def update(self) -> None:
        """Lit les touches des deux joueurs et met a jour le modele pendant la course."""
        if self.model.state != GameState.RACING:
            return

        for car in self.model.cars:
            player_input = self.input_handler.get_inputs(car.player_id)
            self.apply_input(car, player_input)

        self.model.update()

    def apply_input(self, car, player_input: dict) -> None:
        """Transmet les commandes clavier a la voiture concernee."""
        if player_input["accelerate"]:
            car.accelerate()
        elif player_input["brake"]:
            if car.forward_speed > 0.15:
                car.brake()
            else:
                car.reverse()

        if player_input["left"]:
            car.turn_left()
        if player_input["right"]:
            car.turn_right()

    def render(self) -> None:
        """Demande a la vue de redessiner la fenetre."""
        self.view.draw(self.model)

    def quit(self) -> None:
        """Ferme Pygame et quitte le programme."""
        self.running = False
        pygame.quit()
        sys.exit()
