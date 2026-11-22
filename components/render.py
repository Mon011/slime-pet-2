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

    def __init__(self, texture_path = None, source_rectangle = None, is_animated = False, rotation = 0, animation_speed = 10, color = None, frames = 0):
        self.texture_path = texture_path
        self.source_rectangle = source_rectangle
        self.is_animated = is_animated
        self.animation_speed = animation_speed
        self.color = color
        self.rotation = rotation
        self.frames = frames

