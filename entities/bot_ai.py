from __future__ import annotations
import random
from typing import TYPE_CHECKING
from config import BALL_BOUNCE, BALL_GRAVITY, GOAL_WIDTH, GROUND_Y, SCREEN_WIDTH

if TYPE_CHECKING:
    from .bola import Ball
    from .pemain import Player


class BotAI:
    def __init__(self, bot: Player) -> None:
        self.bot: Player = bot

    def predict_ball_landing_x(self, ball: Ball) -> float:
        sim_x = ball.x
        sim_y = ball.y
        sim_vx = ball.vel_x
        sim_vy = ball.vel_y

        for _ in range(90):
            sim_vy += BALL_GRAVITY
            sim_x += sim_vx
            sim_y += sim_vy

            if sim_x < GOAL_WIDTH + ball.radius:
                sim_x = float(GOAL_WIDTH + ball.radius)
                sim_vx = -sim_vx * BALL_BOUNCE
            elif sim_x > SCREEN_WIDTH - GOAL_WIDTH - ball.radius:
                sim_x = float(SCREEN_WIDTH - GOAL_WIDTH - ball.radius)
                sim_vx = -sim_vx * BALL_BOUNCE

            if sim_y >= GROUND_Y - self.bot.radius:
                break
        return sim_x

    def update(self, ball: Ball) -> None:
        self.bot.stop()

        predicted_x = self.predict_ball_landing_x(ball)
        dx = ball.x - self.bot.x
        dy = ball.y - self.bot.y
        defend_x = SCREEN_WIDTH - GOAL_WIDTH - 65

        if ball.x < SCREEN_WIDTH * 0.45 and ball.vel_x < 3:
            target_x = float(defend_x)
            if abs(self.bot.x - target_x) > 12:
                if self.bot.x < target_x:
                    self.bot.move_right()
                else:
                    self.bot.move_left()
        else:
            # Stay slightly right of the landing spot to strike toward the left goal
            target_x = min(max(predicted_x + 28, SCREEN_WIDTH * 0.35), SCREEN_WIDTH - GOAL_WIDTH - 25)

            if abs(self.bot.x - target_x) > 14:
                if self.bot.x < target_x:
                    self.bot.move_right()
                else:
                    self.bot.move_left()

            if -130 < dx < 45 and ball.y < GROUND_Y - 85 and ball.vel_y > -4:
                if random.random() < 0.25:
                    self.bot.jump()

            # Jump to clear the ball when it slips behind the bot
            if ball.x > self.bot.x + 10 and self.bot.is_on_ground:
                self.bot.jump()

        if -75 < dx < 10 and abs(dy) < 55:
            if random.random() < 0.45:
                self.bot.kick()
