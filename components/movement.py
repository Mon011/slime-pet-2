from .component import Component
from .direction import Direction

class Movement(Component):
    speed: float
    jump_force: float = 0
    direction: Direction
    
    def __init__(self):
        self.speed = 0
        self.jump_force = 0
        self.direction = Direction.NONE

    def __init__(self, speed, direction, jump_force = 0):
       self.speed = speed 
       self.direction = direction
       self.jump_force = jump_force
