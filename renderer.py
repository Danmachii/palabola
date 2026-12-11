from __future__ import annotations
import math
from typing import TYPE_CHECKING
import pygame
from config import (
    COLOR_BLACK,
    COLOR_DARK_GRAY,
    COLOR_DIRT,
    COLOR_GOLD,
    COLOR_GRASS,
    COLOR_GRASS_STRIPE,
    COLOR_GRAY,
    COLOR_GREEN_ACTIVE,
    COLOR_P1_BLUE,
    COLOR_P2_RED,
    COLOR_SKY_BOTTOM,
    COLOR_SKY_TOP,
    COLOR_WHITE,
    GROUND_Y,
    POST_RADIUS,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)

if TYPE_CHECKING:
    from entities import Ball, Goal, Player
    from game import Game


class Renderer:
    def __init__(self, screen: pygame.Surface) -> None:
        self.screen: pygame.Surface = screen
        self.font_large: pygame.font.Font = pygame.font.SysFont("impact", 72)
        self.font_medium: pygame.font.Font = pygame.font.SysFont("trebuchetms", 34, bold=True)
        self.font_small: pygame.font.Font = pygame.font.SysFont("consolas", 17, bold=True)
        self.font_badge: pygame.font.Font = pygame.font.SysFont("consolas", 13, bold=True)

    def draw_stadium(self) -> None:
        self.screen.fill(COLOR_SKY_TOP)
        pygame.draw.rect(self.screen, COLOR_SKY_BOTTOM, (0, 180, SCREEN_WIDTH, GROUND_Y - 180))

        pygame.draw.rect(self.screen, (35, 45, 65), (0, 320, SCREEN_WIDTH, 180))
        for row in range(345, 490, 28):
            for col in range(30, SCREEN_WIDTH - 20, 25):
                crowd_color = (70, 85, 110) if (row + col) % 2 == 0 else (55, 70, 95)
                pygame.draw.circle(self.screen, crowd_color, (col, row), 9)

        pygame.draw.rect(self.screen, (200, 160, 40), (0, GROUND_Y - 35, SCREEN_WIDTH, 35))
        pygame.draw.line(self.screen, COLOR_WHITE, (0, GROUND_Y - 35), (SCREEN_WIDTH, GROUND_Y - 35), 3)

        pygame.draw.rect(self.screen, COLOR_GRASS, (0, GROUND_Y, SCREEN_WIDTH, SCREEN_HEIGHT - GROUND_Y))
        for x in range(0, SCREEN_WIDTH, 100):
            pygame.draw.rect(self.screen, COLOR_GRASS_STRIPE, (x, GROUND_Y, 50, SCREEN_HEIGHT - GROUND_Y))

        pygame.draw.rect(self.screen, COLOR_DIRT, (0, SCREEN_HEIGHT - 25, SCREEN_WIDTH, 25))
        pygame.draw.line(self.screen, COLOR_WHITE, (0, GROUND_Y), (SCREEN_WIDTH, GROUND_Y), 4)
        pygame.draw.circle(self.screen, COLOR_WHITE, (SCREEN_WIDTH // 2, GROUND_Y), 50, 3)

    def draw_player(self, player: Player) -> None:
        cx, cy = int(player.x), int(player.y)
        facing_dir = 1 if player.is_facing_right else -1

        shoe_x = cx + facing_dir * 10
        shoe_y = cy + player.radius - 6
        if player.is_kicking:
            shoe_x += facing_dir * 24
            shoe_y -= 12
            swing_rect = pygame.Rect(cx - 40, cy - 20, 80, 60)
            start_angle = 0.0 if player.is_facing_right else 2.2
            end_angle = 0.9 if player.is_facing_right else 3.14
            pygame.draw.arc(self.screen, COLOR_WHITE, swing_rect, start_angle, end_angle, 3)

        shoe_rect = pygame.Rect(0, 0, 28, 14)
        shoe_rect.center = (shoe_x, shoe_y)
        pygame.draw.rect(self.screen, COLOR_DARK_GRAY, shoe_rect, border_radius=5)
        pygame.draw.rect(self.screen, COLOR_WHITE, shoe_rect, 2, border_radius=5)

        pygame.draw.circle(self.screen, player.primary_color, (cx, cy), player.radius)
        pygame.draw.circle(self.screen, player.outline_color, (cx, cy), player.radius, 3)

        pygame.draw.line(
            self.screen,
            COLOR_WHITE,
            (cx - player.radius + 3, cy - 10),
            (cx + player.radius - 3, cy - 10),
            6,
        )

        eye_x = cx + facing_dir * 13
        eye_y = cy - 4
        pygame.draw.circle(self.screen, COLOR_WHITE, (eye_x, eye_y), 8)
        pygame.draw.circle(self.screen, COLOR_BLACK, (eye_x + facing_dir * 3, eye_y), 4)

    def draw_ball(self, ball: Ball) -> None:
        cx, cy = int(ball.x), int(ball.y)
        pygame.draw.circle(self.screen, COLOR_WHITE, (cx, cy), ball.radius)

        base_angle = ball.x * 0.05
        pentagon_points: list[tuple[float, float]] = []
        for i in range(5):
            angle = base_angle + i * (2 * math.pi / 5)
            inner_x = cx + math.cos(angle) * (ball.radius * 0.42)
            inner_y = cy + math.sin(angle) * (ball.radius * 0.42)
            pentagon_points.append((inner_x, inner_y))

            outer_x = cx + math.cos(angle) * ball.radius
            outer_y = cy + math.sin(angle) * ball.radius
            pygame.draw.line(self.screen, COLOR_BLACK, (inner_x, inner_y), (outer_x, outer_y), 2)

        pygame.draw.polygon(self.screen, COLOR_BLACK, pentagon_points)
        pygame.draw.circle(self.screen, COLOR_BLACK, (cx, cy), ball.radius, 2)

    def draw_goal(self, goal: Goal) -> None:
        net_color = (210, 210, 210)
        for offset_x in range(0, goal.width + 1, 12):
            pygame.draw.line(self.screen, net_color, (goal.x + offset_x, goal.y), (goal.x + offset_x, GROUND_Y), 1)
        for offset_y in range(0, goal.height + 1, 12):
            pygame.draw.line(
                self.screen,
                net_color,
                (goal.x, goal.y + offset_y),
                (goal.x + goal.width, goal.y + offset_y),
                1,
            )

        frame = pygame.Rect(goal.x, goal.y, goal.width, goal.height)
        pygame.draw.rect(self.screen, COLOR_WHITE, frame, 4)

        pygame.draw.circle(self.screen, COLOR_WHITE, (goal.post_x, goal.post_y), POST_RADIUS)
        pygame.draw.circle(self.screen, COLOR_GRAY, (goal.post_x, goal.post_y), POST_RADIUS, 2)

    def _draw_speaker_indicator(self, is_muted: bool) -> None:
        badge_rect = pygame.Rect(SCREEN_WIDTH - 92, 20, 74, 30)
        border_color = COLOR_P2_RED if is_muted else COLOR_GREEN_ACTIVE
        pygame.draw.rect(self.screen, COLOR_DARK_GRAY, badge_rect, border_radius=6)
        pygame.draw.rect(self.screen, border_color, badge_rect, 2, border_radius=6)

        sx = badge_rect.x + 10
        sy = badge_rect.centery
        icon_color = COLOR_GRAY if is_muted else COLOR_WHITE

        pygame.draw.rect(self.screen, icon_color, (sx, sy - 4, 5, 8))
        pygame.draw.polygon(
            self.screen,
            icon_color,
            [(sx + 4, sy - 4), (sx + 12, sy - 8), (sx + 12, sy + 8), (sx + 4, sy + 4)],
        )

        if is_muted:
            pygame.draw.line(self.screen, COLOR_P2_RED, (sx + 15, sy - 5), (sx + 23, sy + 5), 2)
            pygame.draw.line(self.screen, COLOR_P2_RED, (sx + 23, sy - 5), (sx + 15, sy + 5), 2)
        else:
            pygame.draw.arc(self.screen, COLOR_GREEN_ACTIVE, (sx + 11, sy - 6, 8, 12), -0.9, 0.9, 2)
            pygame.draw.arc(self.screen, COLOR_GREEN_ACTIVE, (sx + 14, sy - 9, 10, 18), -0.9, 0.9, 2)

        label_color = COLOR_P2_RED if is_muted else COLOR_WHITE
        label = self.font_badge.render("[M]", True, label_color)
        self.screen.blit(label, (badge_rect.right - label.get_width() - 8, sy - label.get_height() // 2))

    def draw_hud(self, game: Game) -> None:
        scoreboard = pygame.Rect(SCREEN_WIDTH // 2 - 170, 15, 340, 68)
        pygame.draw.rect(self.screen, COLOR_DARK_GRAY, scoreboard, border_radius=10)
        pygame.draw.rect(self.screen, COLOR_WHITE, scoreboard, 3, border_radius=10)

        score_p1_text = self.font_medium.render(str(game.score_p1), True, COLOR_P1_BLUE)
        self.screen.blit(score_p1_text, (SCREEN_WIDTH // 2 - 115 - score_p1_text.get_width() // 2, 28))

        score_p2_text = self.font_medium.render(str(game.score_p2), True, COLOR_P2_RED)
        self.screen.blit(score_p2_text, (SCREEN_WIDTH // 2 + 115 - score_p2_text.get_width() // 2, 28))

        seconds_left = math.ceil(game.time_remaining)
        timer_color = COLOR_GOLD if seconds_left > 10 else COLOR_P2_RED
        timer_text = self.font_medium.render(f"{seconds_left:02d}", True, timer_color)
        self.screen.blit(timer_text, (SCREEN_WIDTH // 2 - timer_text.get_width() // 2, 28))

        self._draw_speaker_indicator(game.sound.is_muted)

        mode_label = "BOT AI" if game.player_two.is_bot else "MANUAL"
        footer_text = f"P1: WASD (S=Tendang) | P2 [{mode_label}]: Panah | [TAB] AI | [P] Pause | [M] Audio"
        footer = self.font_small.render(footer_text, True, COLOR_WHITE)
        self.screen.blit(footer, (SCREEN_WIDTH // 2 - footer.get_width() // 2, SCREEN_HEIGHT - 22))

    def draw_menu_overlay(self, is_bot_mode: bool) -> None:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 14, 24, 185))
        self.screen.blit(overlay, (0, 0))

        cx, cy = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
        title = self.font_large.render("PALABOLA", True, COLOR_GOLD)
        title_shadow = self.font_large.render("PALABOLA", True, COLOR_BLACK)
        self.screen.blit(title_shadow, (cx - title.get_width() // 2 + 4, cy - 136))
        self.screen.blit(title, (cx - title.get_width() // 2, cy - 140))

        mode_name = "1P vs BOT AI" if is_bot_mode else "2P LOKAL (MANUAL)"
        mode_text = self.font_medium.render(f"Mode: {mode_name}", True, COLOR_WHITE)
        self.screen.blit(mode_text, (cx - mode_text.get_width() // 2, cy - 42))

        start_text = self.font_small.render("Tekan [ENTER] atau [SPACE] untuk Mulai Pertandingan", True, COLOR_GOLD)
        self.screen.blit(start_text, (cx - start_text.get_width() // 2, cy + 28))

        toggle_text = self.font_small.render("Tekan [TAB] untuk Ganti Mode  |  [M] Mute Audio", True, COLOR_GRAY)
        self.screen.blit(toggle_text, (cx - toggle_text.get_width() // 2, cy + 62))

    def draw_goal_banner(self, scorer_label: str) -> None:
        banner = self.font_large.render("GOOOAAALLL!", True, COLOR_GOLD)
        shadow = self.font_large.render("GOOOAAALLL!", True, COLOR_BLACK)
        x = SCREEN_WIDTH // 2 - banner.get_width() // 2
        y = SCREEN_HEIGHT // 2 - 90
        self.screen.blit(shadow, (x + 4, y + 4))
        self.screen.blit(banner, (x, y))

        sub = self.font_medium.render(f"Dicetak oleh {scorer_label}", True, COLOR_WHITE)
        self.screen.blit(sub, (SCREEN_WIDTH // 2 - sub.get_width() // 2, y + 80))

    def draw_pause_overlay(self) -> None:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 175))
        self.screen.blit(overlay, (0, 0))

        cx, cy = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
        title = self.font_large.render("PAUSE", True, COLOR_GOLD)
        self.screen.blit(title, (cx - title.get_width() // 2, cy - 95))

        resume = self.font_small.render("Tekan [P] atau [ESC] untuk Lanjut", True, COLOR_WHITE)
        self.screen.blit(resume, (cx - resume.get_width() // 2, cy + 8))

        extra = self.font_small.render("Tekan [R] Mulai Ulang  |  [M] Mute Audio", True, COLOR_GRAY)
        self.screen.blit(extra, (cx - extra.get_width() // 2, cy + 40))

    def draw_game_over_overlay(self, score_p1: int, score_p2: int) -> None:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 185))
        self.screen.blit(overlay, (0, 0))

        cx, cy = SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2
        title = self.font_large.render("WAKTU HABIS!", True, COLOR_WHITE)
        self.screen.blit(title, (cx - title.get_width() // 2, cy - 120))

        if score_p1 > score_p2:
            winner_text, winner_color = "PLAYER 1 (BIRU) MENANG!", COLOR_P1_BLUE
        elif score_p2 > score_p1:
            winner_text, winner_color = "PLAYER 2 (MERAH) MENANG!", COLOR_P2_RED
        else:
            winner_text, winner_color = "PERTANDINGAN SERI (DRAW)!", COLOR_GOLD

        winner = self.font_medium.render(winner_text, True, winner_color)
        self.screen.blit(winner, (cx - winner.get_width() // 2, cy - 25))

        restart = self.font_small.render("Tekan [R] untuk Main Lagi  |  [ESC] ke Menu", True, COLOR_GRAY)
        self.screen.blit(restart, (cx - restart.get_width() // 2, cy + 45))

    def render(self, game: Game) -> None:
        self.draw_stadium()
        self.draw_player(game.player_one)
        self.draw_player(game.player_two)
        self.draw_ball(game.ball)
        self.draw_goal(game.left_goal)
        self.draw_goal(game.right_goal)
        self.draw_hud(game)

        if game.state == "menu":
            self.draw_menu_overlay(game.player_two.is_bot)
        elif game.state == "goal":
            self.draw_goal_banner(game.last_scorer)
        elif game.state == "paused":
            self.draw_pause_overlay()
        elif game.state == "game_over":
            self.draw_game_over_overlay(game.score_p1, game.score_p2)

        pygame.display.flip()
