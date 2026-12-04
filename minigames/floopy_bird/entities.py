from pyray import Rectangle
from components import Render, Position, Hitbox, Movement, Obstacle
from components.direction import Direction
from config import GAME_HEIGHT
from entities import Entity, EntityType
import texture_resources as tex

TUBE_WIDTH = 40
TUBE_SPEED = 2.5

def create_tubes(x: float, gap_y: float, gap_height: float) -> tuple[Entity, Entity]:
    bottom_y = gap_y + gap_height
    top = _create_tube(x, 0, gap_y, flipped=True)
    bottom = _create_tube(x, bottom_y, GAME_HEIGHT - bottom_y, flipped=False)
    return top, bottom

def _create_tube(x: float, y: float, height: float, flipped: bool) -> Entity:
    source_height = height
    if flipped:
        source_height = -source_height

    return Entity(
        EntityType.TUBE,
        Render(tex.TUBE, Rectangle(0, 0, TUBE_WIDTH, source_height)),
        Position(x, y),
        Hitbox(Rectangle(0, 0, TUBE_WIDTH, height)),
        Movement(TUBE_SPEED, Direction.LEFT),
        Obstacle(is_deadly=True, damage=0),
    )
