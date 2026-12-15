from .component import Component
from pyray import *


class Render(Component):
    texture_path: str
    source_rectangle: Rectangle
    is_animated: bool
    animation_speed: int
    frames: int
    rotation: int
    color: Color
    scale: float
    animation_start_time: float
    on_animation_end: callable
    radius: float
    thickness: float

    def __init__(
        self,
        texture_path=None,
        source_rectangle=None,
        is_animated=False,
        rotation=0,
        animation_speed=10,
        color=None,
        frames=0,
        scale=1,
        animation_start_time=0,
        on_animation_end=None,
        radius=None,
        thickness=1,
    ):
        self.texture_path = texture_path
        self.source_rectangle = source_rectangle
        self.is_animated = is_animated
        self.animation_speed = animation_speed
        self.color = color
        self.rotation = rotation
        self.frames = frames
        self.scale = scale
        self.animation_start_time = animation_start_time
        self.on_animation_end = on_animation_end
        self.radius = radius
        self.thickness = thickness
