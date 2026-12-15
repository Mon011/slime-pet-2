from pyray import Rectangle, ORANGE, BLACK, RED, GOLD
from components import (
    Render,
    Position,
    Hitbox,
    Clickable,
    Movement,
    Obstacle,
    Stats,
    Collectible,
    Audio,
)
from entities import Entity, EntityType, SLIME_WIDTH, SLIME_HEIGHT
import texture_resources as tex


def create_center_slime(center_x: float, center_y: float) -> Entity:
    return Entity(
        EntityType.SLIME,
        Render(tex.SLIME_SPRITE),
        Position(center_x - SLIME_WIDTH / 2, center_y - SLIME_HEIGHT / 2),
        Hitbox(Rectangle(0, 0, SLIME_WIDTH, SLIME_HEIGHT)),
    )


def create_circle(
    center_x: float, center_y: float, radius: float, thickness: float, on_click
) -> Entity:
    return Entity(
        EntityType.CIRCLE,
        Render(color=ORANGE, radius=radius, thickness=thickness),
        Position(center_x - radius, center_y - radius),
        Hitbox(radius=radius, thickness=thickness),
        Clickable(on_click),
    )


def create_bullet(
    x: float,
    y: float,
    direction_x: float,
    direction_y: float,
    radius: float,
    thickness: float,
) -> Entity:
    return Entity(
        EntityType.BULLET,
        Render(color=BLACK, radius=radius, thickness=thickness),
        Position(x - radius, y - radius),
        Hitbox(radius=radius),
        Movement(speed=10, x=direction_x, y=direction_y),
        Stats(health=1, damage=1, is_projectile=True),
        Audio(tex.GUNSHOT_AUDIO, autoplay=True),
    )


def create_enemy(
    x: float, y: float, direction_x: float, direction_y: float, speed: float
) -> Entity:
    return Entity(
        EntityType.ENEMY,
        Render(tex.SLIME_SPRITE, color=RED),
        Position(x, y),
        Hitbox(Rectangle(0, 0, SLIME_WIDTH, SLIME_HEIGHT)),
        Movement(speed, x=direction_x, y=direction_y),
        Obstacle(is_deadly=True, damage=0),
        Stats(health=2, damage=1),
    )


def create_friend_slime(
    x: float, y: float, direction_x: float, direction_y: float, speed: float, on_collect
) -> Entity:
    return Entity(
        EntityType.FRIEND,
        Render(tex.SLIME_SPRITE, color=GOLD),
        Position(x, y),
        Hitbox(Rectangle(0, 0, SLIME_WIDTH, SLIME_HEIGHT)),
        Movement(speed, x=direction_x, y=direction_y),
        Collectible(on_collect),
        Audio(tex.COIN_AUDIO, trigger="collect"),
        Stats(health=1, damage=1),
    )
