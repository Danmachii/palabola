# Display and game loop
SCREEN_WIDTH: int = 1000
SCREEN_HEIGHT: int = 600
FPS: int = 60
GROUND_Y: int = 500
MATCH_DURATION: float = 60.0
GOAL_PAUSE_DURATION: float = 1.5
WINDOW_TITLE: str = "Palabola - Head Soccer 2D"

# Movement and bounce physics
PLAYER_GRAVITY: float = 0.55
BALL_GRAVITY: float = 0.45
BALL_BOUNCE: float = 0.78
AIR_FRICTION: float = 0.992
GROUND_FRICTION: float = 0.96

# Goal dimensions
GOAL_WIDTH: int = 65
GOAL_HEIGHT: int = 170
POST_RADIUS: int = 8

# RGB color palette
COLOR_WHITE: tuple[int, int, int] = (255, 255, 255)
COLOR_BLACK: tuple[int, int, int] = (20, 20, 20)
COLOR_SKY_TOP: tuple[int, int, int] = (25, 35, 65)
COLOR_SKY_BOTTOM: tuple[int, int, int] = (65, 105, 165)
COLOR_GRASS: tuple[int, int, int] = (46, 160, 67)
COLOR_GRASS_STRIPE: tuple[int, int, int] = (40, 145, 60)
COLOR_DIRT: tuple[int, int, int] = (110, 75, 45)
COLOR_P1_BLUE: tuple[int, int, int] = (50, 130, 240)
COLOR_P1_DARK: tuple[int, int, int] = (30, 80, 170)
COLOR_P2_RED: tuple[int, int, int] = (235, 65, 65)
COLOR_P2_DARK: tuple[int, int, int] = (160, 35, 35)
COLOR_GOLD: tuple[int, int, int] = (255, 215, 0)
COLOR_GRAY: tuple[int, int, int] = (180, 180, 190)
COLOR_DARK_GRAY: tuple[int, int, int] = (50, 55, 65)
COLOR_GREEN_ACTIVE: tuple[int, int, int] = (46, 213, 115)
