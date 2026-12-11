from __future__ import annotations
import math
import random
from config import AIR_FRICTION, BALL_BOUNCE, BALL_GRAVITY, GROUND_FRICTION, GROUND_Y, SCREEN_WIDTH


class Ball:
    MAX_SPEED: float = 19.0

    def __init__(self) -> None:
        self.radius: int = 20
        self.x: float = 0.0
        self.y: float = 0.0
        self.vel_x: float = 0.0
        self.vel_y: float = 0.0
        self.reset()

    def reset(self) -> None:
        self.x = float(SCREEN_WIDTH // 2)
        self.y = 160.0
        self.vel_x = random.choice([-2.0, -1.0, 1.0, 2.0])
        self.vel_y = 0.0

    def update(self) -> bool:
        has_bounced = False

        self.vel_y += BALL_GRAVITY
        self.vel_x *= AIR_FRICTION
        self.x += self.vel_x
        self.y += self.vel_y

        if self.y + self.radius >= GROUND_Y:
            self.y = float(GROUND_Y - self.radius)
            if abs(self.vel_y) > 2.4:
                has_bounced = True
            self.vel_y = -self.vel_y * BALL_BOUNCE
            self.vel_x *= GROUND_FRICTION
            if abs(self.vel_y) < 1.2:
                self.vel_y = 0.0

        if self.y - self.radius <= 0:
            self.y = float(self.radius)
            if abs(self.vel_y) > 2.0:
                has_bounced = True
            self.vel_y = -self.vel_y * BALL_BOUNCE

        if self.x - self.radius <= 0:
            self.x = float(self.radius)
            if abs(self.vel_x) > 2.0:
                has_bounced = True
            self.vel_x = -self.vel_x * BALL_BOUNCE
        elif self.x + self.radius >= SCREEN_WIDTH:
            self.x = float(SCREEN_WIDTH - self.radius)
            if abs(self.vel_x) > 2.0:
                has_bounced = True
            self.vel_x = -self.vel_x * BALL_BOUNCE

        speed = math.hypot(self.vel_x, self.vel_y)
        if speed > self.MAX_SPEED:
            scale = self.MAX_SPEED / speed
            self.vel_x *= scale
            self.vel_y *= scale

        return has_bounced
