from abc import ABC, abstractmethod
from components import singleton, GameState
from entities import Entity
from enum import Enum
from events import on_event, OnCoinIncreaseEvent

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

def navigate_to(game_state: GameState):
    from entities import slime_data
    if slime_data.hunger <= 0 and game_state in MINIGAME_STATES:
        return
    singleton.state = game_state

