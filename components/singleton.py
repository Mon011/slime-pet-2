import typing
from .game_state import GameState
from .game_data import GameData


class Singleton:
    initial_game: bool
    previous_state: GameState
    state_data: GameData
    exit_requested: bool

    def __init__(self):
        self.initial_game = True
        self._state = GameState.MENU
        self.previous_state = None
        self.exit_requested = False
        self.state_data = GameData([])

    @property
    def state(self) -> GameState:
        return self._state

    @state.setter
    def state(self, new_state: GameState):
        if new_state != self._state:
            self.previous_state = self._state
            self._state = new_state


singleton = Singleton()
