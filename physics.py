import math
import pygame
from config import GROUND_Y
from entities.bola import Ball
from entities.pemain import Player


def resolve_player_collision(player_one: Player, player_two: Player) -> None:
    dx = player_two.x - player_one.x
    dy = player_two.y - player_one.y
    distance = math.hypot(dx, dy)
    min_distance = player_one.radius + player_two.radius

    if 0 < distance < min_distance:
        overlap = (min_distance - distance) * 0.5
        nx = dx / distance
        player_one.x -= nx * overlap
        player_two.x += nx * overlap


def resolve_player_ball_collision(player: Player, ball: Ball) -> str | None:
    if player.is_kicking:
        kick_rect = player.get_kick_hitbox()
        ball_rect = pygame.Rect(
            int(ball.x - ball.radius),
            int(ball.y - ball.radius),
            ball.radius * 2,
            ball.radius * 2,
        )
        if kick_rect.colliderect(ball_rect):
            facing_dir = 1 if player.is_facing_right else -1
            ball.vel_x = facing_dir * 15.5
            ball.vel_y = -10.5
            player.is_kicking = False
            return "kick"

    dx = ball.x - player.x
    dy = ball.y - player.y
    distance = math.hypot(dx, dy)
    min_distance = ball.radius + player.radius

    if distance < min_distance:
        if distance == 0:
            dx, dy, distance = 0.0, -1.0, 1.0

        nx = dx / distance
        ny = dy / distance

        # Push ball outside the head radius so it never gets trapped inside the player
        overlap = min_distance - distance
        ball.x += nx * (overlap + 1.0)
        ball.y += ny * (overlap + 1.0)

        if ball.y + ball.radius > GROUND_Y:
            ball.y = float(GROUND_Y - ball.radius)
            ball.vel_y = -9.0
            ball.vel_x += (1 if player.is_facing_right else -1) * 5.0

        rel_vx = ball.vel_x - player.vel_x
        rel_vy = ball.vel_y - player.vel_y
        normal_speed = rel_vx * nx + rel_vy * ny

        if normal_speed < 0:
            restitution = 0.85
            impulse = -(1 + restitution) * normal_speed
            ball.vel_x += impulse * nx + (player.vel_x * 0.35)
            ball.vel_y += impulse * ny + (player.vel_y * 0.35)

            if ny < -0.3:
                ball.vel_y = min(ball.vel_y, -8.5)
            return "header"

    return None
