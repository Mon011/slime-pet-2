import random
from config import GAME_WIDTH, GAME_HEIGHT, GAME_SCALE
from minigames.minigame import Minigame
from pyray import *
from components import singleton, Position
from entities import SLIME_WIDTH, SLIME_HEIGHT
from .entities import (
    Entity,
    create_center_slime,
    create_circle,
    create_bullet,
    create_enemy,
    create_friend_slime,
)


class SlimeShot(Minigame):
    CIRCLE_RADIUS = 60
    CIRCLE_THICKNESS = 20

    ENEMY_SPEED = 1.5
    ENEMY_SPEED_STEP = 0.01

    SHOTS_PER_SPEED_STEP = 20

    SPAWN_INTERVAL = 3.0
    SPAWN_INTERVAL_STEP = 0.1

    SHOTS_PER_SPAWN_STEP = 10

    MIN_SPAWN_INTERVAL = 0.5
    FRIEND_SPAWN_CHANCE = 0.3
    COIN_GRANT_VALUE = 1

    center_x = GAME_WIDTH / 2
    center_y = GAME_HEIGHT / 2

    def start(self):
        self.add_entity(
            create_circle(
                self.center_x,
                self.center_y,
                self.CIRCLE_RADIUS,
                self.CIRCLE_THICKNESS,
                self._on_shot_zone_clicked,
            )
        )
        self.add_entity(create_center_slime(self.center_x, self.center_y))
        self.last_enemy_spawn_time = get_time()
        self.shots_fired = 0

    def update(self):
        if get_time() - self.last_enemy_spawn_time >= self._get_spawn_interval():
            if random.random() < self.FRIEND_SPAWN_CHANCE:
                self._spawn_friend()
            else:
                self._spawn_enemy()
            self.last_enemy_spawn_time = get_time()

        entities = singleton.state_data.entities
        entities[:] = [e for e in entities if not self._is_off_screen(e)]

    def _is_off_screen(self, bullet: Entity):
        position = bullet.get_component(Position)

        return (
            position.x < 0
            or position.x > GAME_WIDTH
            or position.y < 0
            or position.y > GAME_HEIGHT
        )

    def _on_shot_zone_clicked(self):
        mouse_position = get_mouse_position()
        target_x = mouse_position.x / GAME_SCALE
        target_y = mouse_position.y / GAME_SCALE

        direction_x = target_x - self.center_x
        direction_y = target_y - self.center_y

        bullet = create_bullet(
            self.center_x, self.center_y, direction_x, direction_y, 5, 5
        )
        self.add_entity(bullet)
        self.shots_fired += 1

    def _get_spawn_interval(self) -> float:
        steps = self.shots_fired // self.SHOTS_PER_SPAWN_STEP
        return max(
            self.MIN_SPAWN_INTERVAL,
            self.SPAWN_INTERVAL - steps * self.SPAWN_INTERVAL_STEP,
        )

    def _get_enemy_speed(self) -> float:
        steps = self.shots_fired // self.SHOTS_PER_SPEED_STEP
        return self.ENEMY_SPEED + steps * self.ENEMY_SPEED_STEP

    def _spawn_enemy(self):
        x, y = self._get_random_edge_position()
        direction_x, direction_y = self._get_direction_to_center(x, y)
        self.add_entity(
            create_enemy(x, y, direction_x, direction_y, self._get_enemy_speed())
        )

    def _spawn_friend(self):
        x, y = self._get_random_edge_position()
        direction_x, direction_y = self._get_direction_to_center(x, y)
        self.add_entity(
            create_friend_slime(
                x, y, direction_x, direction_y, self.ENEMY_SPEED, self._collect_friend
            )
        )

    def _collect_friend(self):
        self.collect_coins(self.COIN_GRANT_VALUE)

    def _get_direction_to_center(self, x: float, y: float) -> tuple[float, float]:
        return self.center_x - (x + SLIME_WIDTH / 2), self.center_y - (
            y + SLIME_HEIGHT / 2
        )

    def _get_random_edge_position(self) -> tuple[float, float]:
        max_x = GAME_WIDTH - SLIME_WIDTH
        max_y = GAME_HEIGHT - SLIME_HEIGHT
        side = random.choice(["top", "bottom", "left", "right"])
        if side == "top":
            return random.uniform(0, max_x), 0
        if side == "bottom":
            return random.uniform(0, max_x), max_y
        if side == "left":
            return 0, random.uniform(0, max_y)
        return max_x, random.uniform(0, max_y)
