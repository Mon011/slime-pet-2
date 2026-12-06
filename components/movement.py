from .component import Component

class Movement(Component):
    speed: float
    x: float
    y: float
    jump_force: float

    def __init__(self, speed, x = 0, y = 0, jump_force = 0):
        self.speed = speed
        self.x = x
        self.y = y
        self.jump_force = jump_force
