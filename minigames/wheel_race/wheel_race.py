import random
from components import singleton, Position, Movement, Hitbox
from config import GAME_WIDTH, GAME_HEIGHT
from entities import (
    Entity,
    EntityType,
    create_slime,
    create_border_up,
    create_border_down,
    create_coin,
    SLIME_HEIGHT,
    COIN_WIDTH,
    COIN_HEIGHT,
)
from minigames.minigame import Minigame
from .entities import (
    create_hurdle,
    create_wheelchair_slime,
    create_ground_border_down,
    HURDLE_WIDTH,
    GROUND_HEIGHT,
)
from random import randint


class WheelRace(Minigame):

    HURDLE_GAP = 150
    HURDLE_HEIGHT = 40
    MAX_HURDLE = 30
    COIN_GRANT_VALUE = 1

    def start(self):
        self.add_entity(create_ground_border_down())
        self.add_entity(create_wheelchair_slime(GAME_WIDTH * 0.2, GAME_HEIGHT / 2))

    def update(self):
        self._generate_hurdles()
        self._remove_passed_entities()

    def _generate_hurdles(self):
        hurdles = self._get_hurdles()
        last_x = max(
            (h.get_component(Position).x for h in hurdles), default=GAME_WIDTH - 100
        )

        while len(hurdles) + 1 <= self.MAX_HURDLE:
            last_x += randint(250, 500)
            hurdle = create_hurdle(
                last_x,
                GAME_HEIGHT - GROUND_HEIGHT - self.HURDLE_HEIGHT,
                self.HURDLE_HEIGHT,
                5,
            )
            self.add_entity(hurdle)
            hurdles.append(hurdle)
            self.add_entity(self._generate_coin(last_x, self.HURDLE_HEIGHT))

    def _remove_passed_entities(self):
        entities = singleton.state_data.entities
        entities[:] = [e for e in entities if not self._is_passed(e)]

    def _is_passed(self, entity: Entity) -> bool:
        position = entity.get_component(Position)
        hitbox = entity.get_component(Hitbox)
        return position.x + hitbox.rectangle.width < 0

    def _get_hurdles(self) -> list[Entity]:
        return [e for e in singleton.state_data.entities if e.type == EntityType.HURDLE]

    def _generate_coin(self, hurdle_x: float, gap_y: float) -> Entity:
        x = hurdle_x + (HURDLE_WIDTH - COIN_WIDTH) / 2
        return create_coin(
            x,
            GAME_HEIGHT - GROUND_HEIGHT - self.HURDLE_HEIGHT * 4,
            self._collect_coin,
            Movement(5, x=-1),
        )

    def _collect_coin(self):
        self.collect_coins(self.COIN_GRANT_VALUE)
