import typing
from pyray import Rectangle
from components import (
    Component,
    Render,
    Position,
    Hitbox,
    Movement,
    Controllable,
    Gravity,
    Obstacle,
    Collectible,
    Clickable,
    Audio,
)
from config import GAME_WIDTH, GAME_HEIGHT
import texture_resources as tex
from .entity_type import EntityType


class Entity:
    type: EntityType
    components: list[Component]

    def __init__(self, entity_type: EntityType, *components: Component):
        self.type = entity_type
        self.components = list(components)

    def get_component(self, component_type: type) -> Component:
        for c in self.components:
            if component_type == type(c):
                return c

    def get_components(self, component_type: type) -> list[Component]:
        return [c for c in self.components if component_type == type(c)]

    def has_component(self, component_type: type) -> bool:
        return self.get_component(component_type) is not None


SLIME_WIDTH = 34
SLIME_HEIGHT = 24
SLIME_SPEED = 5


def create_slime(x: float, y: float) -> Entity:
    return Entity(
        EntityType.SLIME,
        Render(tex.SLIME_SPRITE),
        Position(x, y),
        Hitbox(Rectangle(0, 0, SLIME_WIDTH, SLIME_HEIGHT)),
        Movement(SLIME_SPEED),
        Controllable(up=True, down=True, left=True, right=True, jump=False),
        Gravity(),
    )


PET_SLIME_SCALE = 2
SLIME_ANIMATION_FRAMES = 24
SLIME_ANIMATION_SPEED = 12.5


def create_pet_slime(x: float, y: float, on_click: callable) -> Entity:
    return Entity(
        EntityType.SLIME,
        Render(tex.SLIME_SPRITE, scale=PET_SLIME_SCALE),
        Position(x, y),
        Hitbox(
            Rectangle(
                0, 0, SLIME_WIDTH * PET_SLIME_SCALE, SLIME_HEIGHT * PET_SLIME_SCALE
            )
        ),
        Clickable(on_click),
    )


BORDER_THICKNESS = 5


def create_border_up(is_deadly: bool = False, damage: int = 0) -> Entity:
    return _create_border(
        EntityType.BORDER_UP,
        0,
        -BORDER_THICKNESS,
        GAME_WIDTH,
        BORDER_THICKNESS,
        is_deadly,
        damage,
    )


def create_border_down(is_deadly: bool = False, damage: int = 0) -> Entity:
    return _create_border(
        EntityType.BORDER_DOWN,
        0,
        GAME_HEIGHT,
        GAME_WIDTH,
        BORDER_THICKNESS,
        is_deadly,
        damage,
    )


def create_border_left(is_deadly: bool = False, damage: int = 0) -> Entity:
    return _create_border(
        EntityType.BORDER_LEFT,
        -BORDER_THICKNESS,
        0,
        BORDER_THICKNESS,
        GAME_HEIGHT,
        is_deadly,
        damage,
    )


def create_border_right(is_deadly: bool = False, damage: int = 0) -> Entity:
    return _create_border(
        EntityType.BORDER_RIGHT,
        GAME_WIDTH,
        0,
        BORDER_THICKNESS,
        GAME_HEIGHT,
        is_deadly,
        damage,
    )


def _create_border(
    entity_type: EntityType,
    x: float,
    y: float,
    width: float,
    height: float,
    is_deadly: bool,
    damage: int,
) -> Entity:
    return Entity(
        entity_type,
        Position(x, y),
        Hitbox(Rectangle(0, 0, width, height)),
        Obstacle(is_deadly, damage),
    )


COIN_WIDTH = 16
COIN_HEIGHT = 16


def create_coin(
    x: float, y: float, on_collect: callable, movement: Movement = None
) -> Entity:
    components = [
        Render(tex.COIN),
        Position(x, y),
        Hitbox(Rectangle(0, 0, COIN_WIDTH, COIN_HEIGHT)),
        Collectible(on_collect),
        Audio(tex.COIN_AUDIO, trigger="collect"),
    ]
    if movement is not None:
        components.append(movement)
    return Entity(EntityType.COIN, *components)
