import math
from .component import Component
from pyray import *


class Hitbox(Component):
    rectangle: Rectangle
    radius: float
    thickness: float

    def __init__(self, rectangle=None, radius=None, thickness=None):
        if rectangle is None:
            rectangle = Rectangle(0, 0, radius * 2, radius * 2)
        self.rectangle = rectangle
        self.radius = radius
        self.thickness = thickness

    def is_circle(self) -> bool:
        return self.radius is not None

    def inner_radius(self) -> float:
        if self.thickness is None:
            return 0
        return max(0, self.radius - self.thickness)


def get_hitbox_rectangle(hitbox: Hitbox, position) -> Rectangle:
    return Rectangle(
        position.x + hitbox.rectangle.x,
        position.y + hitbox.rectangle.y,
        hitbox.rectangle.width,
        hitbox.rectangle.height,
    )


def get_hitbox_center(hitbox: Hitbox, position) -> Vector2:
    rectangle = get_hitbox_rectangle(hitbox, position)
    return Vector2(
        rectangle.x + rectangle.width / 2, rectangle.y + rectangle.height / 2
    )


def hitbox_contains_point(hitbox: Hitbox, position, point: Vector2) -> bool:
    if not hitbox.is_circle():
        return check_collision_point_rec(point, get_hitbox_rectangle(hitbox, position))

    center = get_hitbox_center(hitbox, position)
    distance = math.hypot(point.x - center.x, point.y - center.y)
    return hitbox.inner_radius() <= distance <= hitbox.radius


def hitboxes_collide(
    hitbox_a: Hitbox, position_a, hitbox_b: Hitbox, position_b
) -> bool:
    if hitbox_a.is_circle() and hitbox_b.is_circle():
        return _circles_collide(hitbox_a, position_a, hitbox_b, position_b)
    if hitbox_a.is_circle():
        return _circle_collides_rectangle(
            hitbox_a, position_a, get_hitbox_rectangle(hitbox_b, position_b)
        )
    if hitbox_b.is_circle():
        return _circle_collides_rectangle(
            hitbox_b, position_b, get_hitbox_rectangle(hitbox_a, position_a)
        )
    return check_collision_recs(
        get_hitbox_rectangle(hitbox_a, position_a),
        get_hitbox_rectangle(hitbox_b, position_b),
    )


def _circles_collide(
    hitbox_a: Hitbox, position_a, hitbox_b: Hitbox, position_b
) -> bool:
    center_a = get_hitbox_center(hitbox_a, position_a)
    center_b = get_hitbox_center(hitbox_b, position_b)
    distance = math.hypot(center_a.x - center_b.x, center_a.y - center_b.y)
    if distance > hitbox_a.radius + hitbox_b.radius:
        return False
    if distance + hitbox_b.radius < hitbox_a.inner_radius():
        return False
    if distance + hitbox_a.radius < hitbox_b.inner_radius():
        return False
    return True


def _circle_collides_rectangle(hitbox: Hitbox, position, rectangle: Rectangle) -> bool:
    center = get_hitbox_center(hitbox, position)
    if not check_collision_circle_rec(center, hitbox.radius, rectangle):
        return False

    corners = [
        (rectangle.x, rectangle.y),
        (rectangle.x + rectangle.width, rectangle.y),
        (rectangle.x, rectangle.y + rectangle.height),
        (rectangle.x + rectangle.width, rectangle.y + rectangle.height),
    ]
    farthest_corner = max(math.hypot(x - center.x, y - center.y) for x, y in corners)
    return farthest_corner >= hitbox.inner_radius()
