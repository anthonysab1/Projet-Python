<<<<<<< HEAD
"""Vue Pygame chargee d'afficher les menus, les terrains, les blocs et la course."""
=======
"""Vue Pygame : affiche la carte de test des terrains et l'etat de derapage."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5

import pygame
from constants import (
    WINDOW_WIDTH,
    TILE_SIZE,
    COLOR_BG,
    COLOR_TEXT,
    COLOR_ACCENT,
    COLOR_PANEL,
    COLOR_PANEL_BORDER,
    TERRAIN_PROPERTIES,
    GameState,
)
from model.game_model import GameModel


class GameView:
    """Affiche l'etat actuel du modele sans le modifier."""

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.small_font = pygame.font.SysFont("Arial", 18)

    def draw(self, model: GameModel) -> None:
        """Dessine l'ecran correspondant a l'etat du modele."""
        self.screen.fill(COLOR_BG)
        if model.state == GameState.MENU:
            self._draw_menu()
        elif model.state == GameState.RACING:
            self._draw_racing(model)
        pygame.display.flip()

    def _draw_menu(self) -> None:
        """Affiche le menu principal."""
        cx = WINDOW_WIDTH // 2
        title_surf = self.font.render("Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Entree)", True), ("QUITTER (Echap)", False)]
        for i, (label, active) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, rect, 2, border_radius=8)
            text_surf = self.font.render(label, True, COLOR_ACCENT if active else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_racing(self, model: GameModel) -> None:
<<<<<<< HEAD
        """Affiche le circuit, la voiture et les informations de course."""
=======
        """Affiche la map de test, la voiture et le terrain courant."""
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
        if model.circuit is None or model.car is None:
            return

        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        surf, rect = model.car.get_rotated_sprite()
        self.screen.blit(surf, rect)

<<<<<<< HEAD
        car = model.car
        terrain_name = TERRAIN_PROPERTIES[car.current_terrain]["name"]
        lap_num = min(car.laps_completed + 1, model.circuit.laps)
        hud_text = (
            f"Tour {lap_num}/{model.circuit.laps} | "
            f"CP {car.next_checkpoint}/{model.circuit.num_checkpoints} | "
            f"{terrain_name} | Vitesse {car.speed:.1f}"
        )
        if car.boost_timer > 0:
            hud_text += " | NITRO !"
        elif car.is_drifting:
            hud_text += " | DRIFT !"

        hud = self.small_font.render(hud_text, True, COLOR_TEXT)
=======
        terrain_name = TERRAIN_PROPERTIES[model.car.current_terrain]["name"]
        drift_txt = "DRIFT !" if model.car.is_drifting else "Adherence"
        color = (255, 160, 40) if model.car.is_drifting else COLOR_TEXT
        hud = self.small_font.render(
            f"Terrain: {terrain_name} | Vitesse: {model.car.speed:.1f} | {drift_txt}",
            True,
            color,
        )
>>>>>>> 2d3a5865bfed3015c1c69d502d200b62c0365ab5
        self.screen.blit(hud, (14, 12))
