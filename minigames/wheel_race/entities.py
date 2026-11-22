from pyray import Rectangle, GREEN
from components import Render, Position, Hitbox, Movement, Obstacle, Gravity, Controllable, Ground
from components.direction import Direction
from config import SCREEN_WIDTH, SCREEN_HEIGHT, DEFAULT_TEXTURE_SCALE
from entities import Entity, EntityType
import texture_resources as tex

HURDLE_WIDTH = 20

def create_hurdle(x: float, y: float, height: float, speed: float) -> Entity:
    source_height = height / DEFAULT_TEXTURE_SCALE

    return Entity(
        EntityType.HURDLE,
        Render(tex.TUBE, Rectangle(0, 0, HURDLE_WIDTH / DEFAULT_TEXTURE_SCALE, source_height)),
        Position(x, y),
        Hitbox(Rectangle(0, 0, HURDLE_WIDTH, height)),
        Movement(speed, Direction.LEFT),
        Obstacle(is_deadly=True, damage=0),
    )

WHEELCHAIR_SLIME_ANIMATION_SPEED = 10
WHEELCHAIR_SLIME_WIDTH = 89 * DEFAULT_TEXTURE_SCALE
WHEELCHAIR_SLIME_HEIGHT = 83 * DEFAULT_TEXTURE_SCALE

def create_wheelchair_slime(x: float, y: float) -> Entity:
    return Entity(
        EntityType.SLIME,
        Movement(0, Direction.NONE, 0),
        Render(texture_path=tex.SLIME_WHEELCHAIR_ANIMATION, is_animated=True, frames=3),
        Position(x, y),
        Hitbox(Rectangle(0, 0, WHEELCHAIR_SLIME_WIDTH, WHEELCHAIR_SLIME_HEIGHT)),
        Gravity(30),
        Controllable(up=False, down=False, left=False, right=False, jump=True),
    )

GROUND_HEIGHT = 80

def create_ground_border_down() -> Entity:
    rectangle = Rectangle(0, 0, SCREEN_WIDTH, GROUND_HEIGHT)
    return Entity(
        EntityType.BORDER_DOWN,
        Render(source_rectangle=rectangle, color=GREEN),
        Position(0, SCREEN_HEIGHT - GROUND_HEIGHT),
        Hitbox(rectangle),
        Obstacle(is_deadly=False, damage=0),
        Ground(),
    )
