from .component import Component

class Stats(Component):
    health: int
    damage: int
    is_projectile: bool

    def __init__(self, health, damage, is_projectile = False):
        self.health = health
        self.damage = damage
        self.is_projectile = is_projectile
