from __future__ import annotations
import math
from typing import TYPE_CHECKING
from config import BALL_BOUNCE, GOAL_HEIGHT, GOAL_WIDTH, GROUND_Y, POST_RADIUS

if TYPE_CHECKING:
    from .bola import Ball


class Goal:
    def __init__(self, x: int, is_left: bool) -> None:
        self.x: int = x
        self.y: int = GROUND_Y - GOAL_HEIGHT
        self.width: int = GOAL_WIDTH
        self.height: int = GOAL_HEIGHT
        self.is_left: bool = is_left

        self.post_x: int = self.x + self.width if self.is_left else self.x
        self.post_y: int = self.y

    def resolve_post_collision(self, ball: Ball) -> bool:
        has_bounced = False

        dx = ball.x - self.post_x
        dy = ball.y - self.post_y
        distance = math.hypot(dx, dy)
        min_distance = ball.radius + POST_RADIUS

        if 0 < distance < min_distance:
            nx = dx / distance
            ny = dy / distance
            overlap = min_distance - distance
            ball.x += nx * overlap
            ball.y += ny * overlap

            dot = ball.vel_x * nx + ball.vel_y * ny
            if dot < 0:
                ball.vel_x = (ball.vel_x - 2 * dot * nx) * BALL_BOUNCE
                ball.vel_y = (ball.vel_y - 2 * dot * ny) * BALL_BOUNCE
                has_bounced = True

        is_above_goal = (ball.x < self.post_x) if self.is_left else (ball.x > self.post_x)
        if is_above_goal and abs(ball.y - self.post_y) < ball.radius + 4:
            if ball.vel_y > 0 and ball.y < self.post_y:
                ball.y = float(self.post_y - ball.radius - 4)
                ball.vel_y = -ball.vel_y * BALL_BOUNCE
                has_bounced = True
            elif ball.vel_y < 0 and ball.y > self.post_y:
                ball.y = float(self.post_y + ball.radius + 4)
                ball.vel_y = -ball.vel_y * BALL_BOUNCE
                has_bounced = True

        return has_bounced

    def is_goal_scored(self, ball: Ball) -> bool:
        if ball.y <= self.y + POST_RADIUS:
            return False
        if self.is_left:
            return ball.x - ball.radius < self.post_x - 10
        return ball.x + ball.radius > self.post_x + 10
