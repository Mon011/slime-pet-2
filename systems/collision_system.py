from .system import System
from components import *
from entities import EntityType, Entity
from events import OnGameOverEvent, on_event
from pyray import *


class CollisionSystem(System):

    def load(self):
        pass

    def update(self):
        self._check_combat()

        slime = self._get_slime_entity()
        if slime is None:
            return

        self._check_collision(slime)

    def unload(self):
        pass

    def _check_combat(self):
        fighters = [
            e
            for e in singleton.state_data.entities
            if e.has_component(Stats)
            and e.has_component(Hitbox)
            and e.has_component(Position)
        ]

        for index, first in enumerate(fighters):
            for second in fighters[index + 1 :]:
                first_stats = first.get_component(Stats)
                second_stats = second.get_component(Stats)
                if first_stats.is_projectile == second_stats.is_projectile:
                    continue
                if first_stats.health <= 0 or second_stats.health <= 0:
                    continue

                if hitboxes_collide(
                    first.get_component(Hitbox),
                    first.get_component(Position),
                    second.get_component(Hitbox),
                    second.get_component(Position),
                ):
                    first_stats.health -= second_stats.damage
                    second_stats.health -= first_stats.damage

        self._remove_destroyed_entities()

    def _remove_destroyed_entities(self):
        entities = singleton.state_data.entities
        entities[:] = [e for e in entities if not self._is_destroyed(e)]

    def _is_destroyed(self, entity: Entity) -> bool:
        stats = entity.get_component(Stats)
        return stats is not None and stats.health <= 0

    def _get_slime_entity(self) -> Entity:
        for entity in singleton.state_data.entities:
            if entity.type == EntityType.SLIME:
                return entity

    def _check_collision(self, slime: Entity):
        slime_hitbox = slime.get_component(Hitbox)
        slime_position = slime.get_component(Position)
        if slime_hitbox is None or slime_position is None:
            return

        for entity in list(singleton.state_data.entities):
            if entity is slime:
                continue

            hitbox = entity.get_component(Hitbox)
            position = entity.get_component(Position)
            if (
                hitbox is None
                or position is None
                or not hitboxes_collide(slime_hitbox, slime_position, hitbox, position)
            ):
                continue

            collectible = entity.get_component(Collectible)
            if collectible is not None:
                if not collectible.collected:
                    collectible.collected = True
                    collectible.on_collect()
                    trigger_audio(entity, "collect")
                continue

            obstacle = entity.get_component(Obstacle)
            if obstacle is not None and obstacle.is_deadly:
                on_event(OnGameOverEvent())
                return
