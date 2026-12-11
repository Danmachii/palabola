import sys
import pygame
from config import (
    COLOR_P1_BLUE,
    COLOR_P1_DARK,
    COLOR_P2_DARK,
    COLOR_P2_RED,
    FPS,
    GOAL_PAUSE_DURATION,
    GOAL_WIDTH,
    MATCH_DURATION,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    WINDOW_TITLE,
)
from entities import Ball, BotAI, Goal, Player
from physics import resolve_player_ball_collision, resolve_player_collision
from renderer import Renderer
from sound import SoundManager


class Game:
    def __init__(self) -> None:
        pygame.mixer.pre_init(22050, -16, 1, 512)
        pygame.init()
        self.screen: pygame.Surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        self.clock: pygame.time.Clock = pygame.time.Clock()

        self.player_one: Player = Player(220, COLOR_P1_BLUE, COLOR_P1_DARK, is_facing_right=True, is_bot=False)
        self.player_two: Player = Player(
            SCREEN_WIDTH - 220,
            COLOR_P2_RED,
            COLOR_P2_DARK,
            is_facing_right=False,
            is_bot=True,
        )
        self.bot_ai: BotAI = BotAI(self.player_two)
        self.ball: Ball = Ball()
        self.left_goal: Goal = Goal(0, is_left=True)
        self.right_goal: Goal = Goal(SCREEN_WIDTH - GOAL_WIDTH, is_left=False)
        self.renderer: Renderer = Renderer(self.screen)
        self.sound: SoundManager = SoundManager()

        self.score_p1: int = 0
        self.score_p2: int = 0
        self.time_remaining: float = MATCH_DURATION
        self.state: str = "menu"
        self.goal_pause_timer: float = 0.0
        self.last_scorer: str = ""
        self.is_running: bool = True

        self.reset_positions()

    def reset_positions(self) -> None:
        self.player_one.reset()
        self.player_two.reset()
        self.ball.reset()

    def start_match(self) -> None:
        self.score_p1 = 0
        self.score_p2 = 0
        self.time_remaining = MATCH_DURATION
        self.state = "playing"
        self.goal_pause_timer = 0.0
        self.last_scorer = ""
        self.reset_positions()
        self.sound.play_whistle()

    def process_input(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m:
                    self.sound.toggle_mute()
                elif event.key == pygame.K_TAB:
                    self.player_two.is_bot = not self.player_two.is_bot

                if self.state == "menu":
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.start_match()

                elif self.state == "playing":
                    if event.key in (pygame.K_p, pygame.K_ESCAPE):
                        self.state = "paused"
                    elif event.key == pygame.K_w:
                        self.player_one.jump()
                    elif event.key == pygame.K_s:
                        self.player_one.kick()
                    elif not self.player_two.is_bot:
                        if event.key == pygame.K_UP:
                            self.player_two.jump()
                        elif event.key == pygame.K_DOWN:
                            self.player_two.kick()

                elif self.state == "paused":
                    if event.key in (pygame.K_p, pygame.K_ESCAPE):
                        self.state = "playing"
                    elif event.key == pygame.K_r:
                        self.start_match()

                elif self.state == "game_over":
                    if event.key == pygame.K_r:
                        self.start_match()
                    elif event.key == pygame.K_ESCAPE:
                        self.reset_positions()
                        self.state = "menu"

        if self.state == "playing":
            keys = pygame.key.get_pressed()

            self.player_one.stop()
            if keys[pygame.K_a]:
                self.player_one.move_left()
            if keys[pygame.K_d]:
                self.player_one.move_right()

            if not self.player_two.is_bot:
                self.player_two.stop()
                if keys[pygame.K_LEFT]:
                    self.player_two.move_left()
                if keys[pygame.K_RIGHT]:
                    self.player_two.move_right()
            else:
                self.bot_ai.update(self.ball)

    def _trigger_ball_contact_sound(self, contact_type: str | None) -> None:
        if contact_type == "kick":
            self.sound.play_kick()
        elif contact_type == "header":
            self.sound.play_header()

    def update(self, delta_time: float) -> None:
        if self.state == "playing":
            self.time_remaining -= delta_time
            if self.time_remaining <= 0:
                self.time_remaining = 0.0
                self.state = "game_over"
                self.sound.play_game_over()
                return

            self.player_one.update()
            self.player_two.update()
            resolve_player_collision(self.player_one, self.player_two)

            if self.ball.update():
                self.sound.play_bounce()

            self._trigger_ball_contact_sound(resolve_player_ball_collision(self.player_one, self.ball))
            self._trigger_ball_contact_sound(resolve_player_ball_collision(self.player_two, self.ball))

            if self.left_goal.resolve_post_collision(self.ball) or self.right_goal.resolve_post_collision(self.ball):
                self.sound.play_bounce()

            if self.left_goal.is_goal_scored(self.ball):
                self.score_p2 += 1
                self.last_scorer = "PLAYER 2 (MERAH)"
                self.state = "goal"
                self.goal_pause_timer = GOAL_PAUSE_DURATION
                self.sound.play_goal()
            elif self.right_goal.is_goal_scored(self.ball):
                self.score_p1 += 1
                self.last_scorer = "PLAYER 1 (BIRU)"
                self.state = "goal"
                self.goal_pause_timer = GOAL_PAUSE_DURATION
                self.sound.play_goal()

        elif self.state == "goal":
            self.ball.update()
            self.goal_pause_timer -= delta_time
            if self.goal_pause_timer <= 0:
                self.reset_positions()
                self.state = "playing"
                self.sound.play_whistle()

    def run(self) -> None:
        while self.is_running:
            delta_time = self.clock.tick(FPS) / 1000.0
            self.process_input()
            self.update(delta_time)
            self.renderer.render(self)
