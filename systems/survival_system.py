import time
from .system import System
from components import singleton, GameState
from entities import slime_data
from events import on_event, OnHealthChangeEvent, OnHungerChangeEvent
from minigames import MINIGAMES
from config import (
    MINIGAME_SECONDS_PER_HUNGER,
    HUNGER_LOSS_PER_INTERVAL,
    GAME_OVER_HEALTH_LOSS,
    HUNGRY_GAME_OVER_HEALTH_LOSS,
    HUNGRY_THRESHOLD,
)


def is_hungry() -> bool:
    return slime_data.hunger < HUNGRY_THRESHOLD


def is_starving() -> bool:
    return slime_data.hunger <= 0


class SurvivalSystem(System):
    def __init__(self):
        self._last_state = singleton.state
        self._last_tick = time.monotonic()
        self._minigame_seconds = 0.0
        self._starve_timer = 0.0

    def load(self):
        pass

    def update(self):
        now = time.monotonic()
        delta = now - self._last_tick
        self._last_tick = now
        state = singleton.state

        if state in MINIGAMES:
            self._minigame_seconds += delta

        if state != self._last_state:
            self._on_state_changed(self._last_state, state)
            self._last_state = state

        if is_starving():
            self._starve_timer += delta
            if self._starve_timer >= 1.0:
                self._starve_timer = 0.0
                on_event(OnHealthChangeEvent(-1))

    def unload(self):
        pass

    def _on_state_changed(self, old: GameState, new: GameState):
        if new == GameState.GAME_OVER and old in MINIGAMES:
            loss = (
                HUNGRY_GAME_OVER_HEALTH_LOSS if is_hungry() else GAME_OVER_HEALTH_LOSS
            )
            on_event(OnHealthChangeEvent(-loss))

        if new not in MINIGAMES and new != GameState.GAME_OVER:
            self._finish_minigame_session()

    def _finish_minigame_session(self):
        intervals = int(self._minigame_seconds // MINIGAME_SECONDS_PER_HUNGER)
        self._minigame_seconds = 0.0
        if intervals > 0:
            on_event(OnHungerChangeEvent(-intervals * HUNGER_LOSS_PER_INTERVAL))
