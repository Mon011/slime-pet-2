from pyray import Texture2D
from config import SCREEN_WIDTH, SCREEN_HEIGHT

CORNER_MARGIN = 24


def top_left_corner(texture: Texture2D, scale: int) -> tuple[int, int]:
    return CORNER_MARGIN, CORNER_MARGIN


def top_right_corner(texture: Texture2D, scale: int) -> tuple[int, int]:
    return int(SCREEN_WIDTH - texture.width * scale - CORNER_MARGIN), CORNER_MARGIN


def bottom_left_corner(texture: Texture2D, scale: int) -> tuple[int, int]:
    return CORNER_MARGIN, int(
        SCREEN_HEIGHT - texture.height / 3 * scale - CORNER_MARGIN
    )


def bottom_right_corner(texture: Texture2D, scale: int) -> tuple[int, int]:
    return int(SCREEN_WIDTH - texture.width * scale - CORNER_MARGIN), int(
        SCREEN_HEIGHT - texture.height / 3 * scale - CORNER_MARGIN
    )
