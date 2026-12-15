from abc import ABC, abstractmethod
from components import singleton, GameState
from entities import Entity
from enum import Enum
from events import on_event, OnCoinIncreaseEvent
from entities import slime_data
from config import WEAK_HEALTH_THRESHOLD

MINIGAME_STATES = (GameState.FLOOPY_BIRD, GameState.WHEEL_RACE, GameState.SLIME_SHOT)


class Minigame(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def update(self):
        pass

    def stop(self):
        singleton.state_data.entities.clear()

    def add_entity(self, entity: Entity):
        singleton.state_data.entities.append(entity)

    def collect_coins(self, amount: int):
        singleton.state_data.collected_coins += amount
        on_event(OnCoinIncreaseEvent(amount))


def can_play_minigames() -> bool:
    return slime_data.hunger > 0 and slime_data.healthpoints >= WEAK_HEALTH_THRESHOLD


def navigate_to(game_state: GameState):
    if game_state in MINIGAME_STATES and not can_play_minigames():
        return
    singleton.state = game_state
