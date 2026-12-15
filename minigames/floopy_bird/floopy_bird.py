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
from .entities import create_tubes, TUBE_WIDTH, TUBE_SPEED


class FloopyBird(Minigame):
    TUBE_GAP = 120
    TUBE_SPACING = 200
    MIN_TUBE_GAP = 90
    MIN_TUBE_SPACING = 120
    TUBE_GAP_STEP = 5
    TUBE_SPACING_STEP = 10
    COINS_PER_STEP = 10
    TUBE_MIN_HEIGHT = 30
    COIN_GRANT_VALUE = 1

    def start(self):
        self.add_entity(
            create_slime(GAME_WIDTH * 0.2, (GAME_HEIGHT - SLIME_HEIGHT) / 2)
        )
        self.add_entity(create_border_up(is_deadly=True))
        self.add_entity(create_border_down(is_deadly=True))

    def update(self):
        self._remove_passed_entities()
        self._generate_tubes()

    def _remove_passed_entities(self):
        entities = singleton.state_data.entities
        entities[:] = [e for e in entities if not self._is_passed(e)]

    def _is_passed(self, entity: Entity) -> bool:
        position = entity.get_component(Position)
        hitbox = entity.get_component(Hitbox)
        return position.x + hitbox.rectangle.width < 0

    def _get_difficulty_steps(self) -> int:
        return singleton.state_data.collected_coins // self.COINS_PER_STEP

    def _get_tube_gap(self) -> int:
        return max(
            self.MIN_TUBE_GAP,
            self.TUBE_GAP - self._get_difficulty_steps() * self.TUBE_GAP_STEP,
        )

    def _get_tube_spacing(self) -> int:
        return max(
            self.MIN_TUBE_SPACING,
            self.TUBE_SPACING - self._get_difficulty_steps() * self.TUBE_SPACING_STEP,
        )

    def _generate_tubes(self):
        tubes = self._get_tubes()
        last_x = max(
            (t.get_component(Position).x for t in tubes),
            default=GAME_WIDTH - self.TUBE_SPACING,
        )

        while last_x + self._get_tube_spacing() <= GAME_WIDTH + self.TUBE_SPACING:
            tube_gap = self._get_tube_gap()
            last_x += self._get_tube_spacing()
            gap_y = random.randint(
                self.TUBE_MIN_HEIGHT, GAME_HEIGHT - self.TUBE_MIN_HEIGHT - tube_gap
            )
            for tube in create_tubes(last_x, gap_y, tube_gap):
                self.add_entity(tube)
            self.add_entity(self._generate_coin(last_x, gap_y, tube_gap))

    def _generate_coin(self, tube_x: float, gap_y: float, tube_gap: float) -> Entity:
        x = tube_x + (TUBE_WIDTH - COIN_WIDTH) / 2
        y = gap_y + (tube_gap - COIN_HEIGHT) / 2
        return create_coin(x, y, self._collect_coin, Movement(TUBE_SPEED, x=-1))

    def _collect_coin(self):
        self.collect_coins(self.COIN_GRANT_VALUE)

    def _get_tubes(self) -> list[Entity]:
        return [e for e in singleton.state_data.entities if e.type == EntityType.TUBE]
