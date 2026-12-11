import pygame
from config import GOAL_WIDTH, GROUND_Y, PLAYER_GRAVITY, SCREEN_WIDTH


class Player:
    def __init__(
        self,
        start_x: float,
        primary_color: tuple[int, int, int],
        outline_color: tuple[int, int, int],
        is_facing_right: bool,
        is_bot: bool = False,
    ) -> None:
        self.start_x: float = start_x
        self.radius: int = 32
        self.x: float = start_x
        self.y: float = float(GROUND_Y - self.radius)
        self.vel_x: float = 0.0
        self.vel_y: float = 0.0
        self.primary_color: tuple[int, int, int] = primary_color
        self.outline_color: tuple[int, int, int] = outline_color
        self.is_facing_right: bool = is_facing_right
        self.is_bot: bool = is_bot

        self.move_speed: float = 5.8
        self.jump_velocity: float = -13.2
        self.is_on_ground: bool = True

        self.is_kicking: bool = False
        self.kick_timer: int = 0
        self.kick_duration: int = 12
        self.kick_cooldown: int = 0
        self.max_kick_cooldown: int = 24

    def reset(self) -> None:
        self.x = self.start_x
        self.y = float(GROUND_Y - self.radius)
        self.vel_x = 0.0
        self.vel_y = 0.0
        self.is_on_ground = True
        self.is_kicking = False
        self.kick_timer = 0
        self.kick_cooldown = 0

    def move_left(self) -> None:
        self.vel_x = -self.move_speed

    def move_right(self) -> None:
        self.vel_x = self.move_speed

    def stop(self) -> None:
        self.vel_x = 0.0

    def jump(self) -> None:
        if self.is_on_ground:
            self.vel_y = self.jump_velocity
            self.is_on_ground = False

    def kick(self) -> None:
        if self.kick_cooldown == 0 and not self.is_kicking:
            self.is_kicking = True
            self.kick_timer = self.kick_duration
            self.kick_cooldown = self.max_kick_cooldown

    def update(self) -> None:
        self.vel_y += PLAYER_GRAVITY
        self.x += self.vel_x
        self.y += self.vel_y

        if self.y + self.radius >= GROUND_Y:
            self.y = float(GROUND_Y - self.radius)
            self.vel_y = 0.0
            self.is_on_ground = True

        left_bound = GOAL_WIDTH - 10 + self.radius
        right_bound = SCREEN_WIDTH - GOAL_WIDTH + 10 - self.radius
        if self.x < left_bound:
            self.x = float(left_bound)
        elif self.x > right_bound:
            self.x = float(right_bound)

        if self.is_kicking:
            self.kick_timer -= 1
            if self.kick_timer <= 0:
                self.is_kicking = False

        if self.kick_cooldown > 0:
            self.kick_cooldown -= 1

    def get_kick_hitbox(self) -> pygame.Rect:
        if self.is_facing_right:
            return pygame.Rect(int(self.x + 5), int(self.y - 5), 48, 45)
        return pygame.Rect(int(self.x - 53), int(self.y - 5), 48, 45)
