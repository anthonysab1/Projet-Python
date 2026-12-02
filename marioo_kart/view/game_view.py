<<<<<<< HEAD
"""Vue Pygame : menu, course 2 joueurs, effet nitro, chrono, pause et victoire."""
=======
"""Vue Pygame : menu, course 2 joueurs, HUD, pause et victoire."""
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3

import math
import pygame
from constants import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
<<<<<<< HEAD
    FPS,
=======
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
    TILE_SIZE,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_ACCENT,
    COLOR_PANEL,
    COLOR_PANEL_BORDER,
    COLOR_P1,
    COLOR_P2,
    GameState,
)
from model.game_model import GameModel


class GameView:
    """Affiche l'etat actuel du modele sans le modifier."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.title_font = pygame.font.SysFont("Arial", 36, bold=True)
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial", 18)

    def draw(self, model: GameModel) -> None:
        """Dessine l'ecran correspondant a l'etat du modele."""
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu()
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        elif model.state == GameState.PAUSED:
            self._draw_racing(model)
            self._draw_paused()
        elif model.state == GameState.FINISHED:
            self._draw_racing(model)
            self._draw_finished(model)
        pygame.display.flip()

    def _draw_menu(self) -> None:
        """Affiche le menu principal avec le rappel des touches."""
        cx = WINDOW_WIDTH // 2
        title_surf = self.title_font.render("Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 150)))

        options = [("JOUER (Entree)", True), ("QUITTER (Echap)", False)]
        for i, (label, active) in enumerate(options):
            y = 300 + i * 80
            rect = pygame.Rect(cx - 150, y - 25, 300, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)
            text_surf = self.font.render(label, True, COLOR_ACCENT if active else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

        controls = self.small_font.render(
            "Joueur 1 : Z Q S D   |   Joueur 2 : Fleches directionnelles", True, COLOR_TEXT
        )
        self.screen.blit(controls, controls.get_rect(center=(cx, 520)))

    def _draw_racing(self, model: GameModel) -> None:
<<<<<<< HEAD
        """Affiche le circuit, les voitures (sans traces au sol) et le HUD."""
=======
        """Affiche le circuit, les deux voitures et le HUD."""
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
        if model.circuit is None:
            return

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        for car in model.cars:
<<<<<<< HEAD
            # Flamme a l'arriere de la voiture lorsque le nitro est actif
            if car.boost_timer > 0:
                rad = math.radians(car.angle)
                fx = int(car.x - math.cos(rad) * 24)
                fy = int(car.y + math.sin(rad) * 24)
                pygame.draw.circle(self.screen, (0, 210, 255), (fx, fy), 8)
                pygame.draw.circle(self.screen, (255, 240, 160), (fx, fy), 4)

            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)

        self._draw_hud(model)

    def _draw_hud(self, model: GameModel) -> None:
        """Affiche la progression des deux joueurs et le chronometre."""
=======
            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)

        self._draw_hud(model)

    def _draw_hud(self, model: GameModel) -> None:
        """Affiche la progression des deux joueurs en haut de l'ecran."""
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
        for idx, car in enumerate(model.cars):
            lap_num = min(car.laps_completed + 1, model.circuit.laps)
            x = 12 if idx == 0 else WINDOW_WIDTH - 340
            panel = pygame.Surface((328, 44), pygame.SRCALPHA)
            panel.fill((15, 15, 25, 190))
            self.screen.blit(panel, (x, 8))

            tag = "NITRO" if car.boost_timer > 0 else ("DRIFT" if car.is_drifting else "OK")
            txt = (
                f"J{car.player_id} | Tour {lap_num}/{model.circuit.laps} | "
                f"CP {car.next_checkpoint}/{model.circuit.num_checkpoints} | {tag}"
            )
            color = COLOR_P1 if car.player_id == 1 else COLOR_P2
            surf = self.small_font.render(txt, True, color)
            self.screen.blit(surf, (x + 10, 19))

<<<<<<< HEAD
        total_sec = model.race_frames / FPS
        minutes = int(total_sec // 60)
        seconds = total_sec % 60
        timer_panel = pygame.Surface((130, 36), pygame.SRCALPHA)
        timer_panel.fill((15, 15, 25, 190))
        self.screen.blit(timer_panel, (WINDOW_WIDTH // 2 - 65, 8))
        timer_txt = self.small_font.render(f"{minutes:02d}:{seconds:04.1f}", True, COLOR_ACCENT)
        self.screen.blit(timer_txt, timer_txt.get_rect(center=(WINDOW_WIDTH // 2, 26)))

=======
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
    def _draw_paused(self) -> None:
        """Affiche le menu de pause par-dessus la course."""
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 10, 18, 165))
        self.screen.blit(overlay, (0, 0))

        cx, cy = WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2
        box = pygame.Rect(cx - 210, cy - 110, 420, 220)
        pygame.draw.rect(self.screen, COLOR_PANEL, box, border_radius=12)
        pygame.draw.rect(self.screen, COLOR_ACCENT, box, 2, border_radius=12)

        title = self.title_font.render("Pause", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, cy - 60)))

        lines = [
            "Entree / Echap : Reprendre",
            "R : Recommencer",
            "M : Menu principal",
        ]
        for i, line in enumerate(lines):
            surf = self.font.render(line, True, COLOR_TEXT)
            self.screen.blit(surf, surf.get_rect(center=(cx, cy - 5 + i * 38)))

    def _draw_finished(self, model: GameModel) -> None:
<<<<<<< HEAD
        """Affiche l'ecran de victoire avec le temps final."""
=======
        """Affiche l'ecran de victoire."""
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 10, 18, 175))
        self.screen.blit(overlay, (0, 0))

        cx, cy = WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2
<<<<<<< HEAD
        box = pygame.Rect(cx - 240, cy - 125, 480, 250)
=======
        box = pygame.Rect(cx - 240, cy - 110, 480, 220)
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
        pygame.draw.rect(self.screen, COLOR_PANEL, box, border_radius=12)
        pygame.draw.rect(self.screen, COLOR_ACCENT, box, 2, border_radius=12)

        win_color = COLOR_P1 if model.winner == 1 else COLOR_P2
        title = self.title_font.render(f"Victoire du Joueur {model.winner} !", True, win_color)
<<<<<<< HEAD
        self.screen.blit(title, title.get_rect(center=(cx, cy - 65)))

        total_sec = model.race_frames / FPS
        time_surf = self.font.render(f"Temps de course : {total_sec:.1f} s", True, COLOR_ACCENT)
        self.screen.blit(time_surf, time_surf.get_rect(center=(cx, cy - 15)))

        hint1 = self.font.render("Entree : Rejouer", True, COLOR_TEXT)
        hint2 = self.font.render("Echap : Menu principal", True, COLOR_TEXT)
        self.screen.blit(hint1, hint1.get_rect(center=(cx, cy + 40)))
        self.screen.blit(hint2, hint2.get_rect(center=(cx, cy + 80)))
=======
        self.screen.blit(title, title.get_rect(center=(cx, cy - 45)))

        hint1 = self.font.render("Entree : Rejouer", True, COLOR_TEXT)
        hint2 = self.font.render("Echap : Menu principal", True, COLOR_TEXT)
        self.screen.blit(hint1, hint1.get_rect(center=(cx, cy + 20)))
        self.screen.blit(hint2, hint2.get_rect(center=(cx, cy + 60)))
>>>>>>> 5963a37044e26f0849d325b0f9b58105af738ba3
