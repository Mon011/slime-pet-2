import math
from .system import System
from components import *

class MovementSystem(System):
    def load(self):
        pass

    def update(self):
        for entity in singleton.state_data.entities:
            movement = entity.get_component(Movement)
            position = entity.get_component(Position)
            if movement is None or position is None:
                continue

            length = math.hypot(movement.x, movement.y)
            
            if length == 0:
                continue

            position.x += movement.x / length * movement.speed
            position.y += movement.y / length * movement.speed

    def unload(self):
        pass
