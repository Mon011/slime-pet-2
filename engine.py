from systems import *
from pyray import *
from config import *
from components import *
from events import Event, on_event
import string_resources as res


class OnGameStateChangedEvent(Event):
    game_state: GameState

    def __init__(self, game_state: GameState):
        self.game_state = game_state
        super().__init__()

    def on_trigger(self):
        engine.on_game_state_changed(self.game_state)


class Engine:
    entities: list
    systems: list
    background_systems: list

    def run(self):
        set_config_flags(FLAG_WINDOW_HIGHDPI)  # This flag fixes resolution scale issue
        init_window(SCREEN_WIDTH, SCREEN_HEIGHT, res.TITLE)
        init_audio_device()
        # set_exit_key(KEY_NULL)
        set_target_fps(TARGET_FPS)
        self.systems = [
            UISystem(),
            SurvivalSystem(),
            EntityGeneratorSystem(),
            ControlSystem(),
            MovementSystem(),
            CollisionSystem(),
            RenderSystem(),
            HudSystem(),
            AudioSystem(),
        ]
        self.background_systems = [GameSaveSystem(), ItemManagementSystem()]
        self._load_background_systems()
        self._load_systems()

        try:
            while not window_should_close() and not singleton.exit_requested:
                begin_drawing()
                self._update_systems()
                self._update_background_systems()
                end_drawing()
        finally:
            self._unload_systems()
            self._unload_background_systems()
            close_window()
            close_audio_device()

    def on_game_state_changed(self, game_state: GameState):
        self._unload_systems()
        self._load_systems()

    def _update_systems(self):
        for system in self.systems:
            previous_state = singleton.state
            system.update()
            if singleton.state != previous_state:
                on_event(OnGameStateChangedEvent(singleton.state))

    def _update_background_systems(self):
        for background_system in self.background_systems:
            background_system.update()

    def _load_systems(self):
        for system in self.systems:
            system.load()

    def _unload_systems(self):
        for system in self.systems:
            system.unload()

    def _load_background_systems(self):
        for background_system in self.background_systems:
            background_system.load()

    def _unload_background_systems(self):
        for background_system in self.background_systems:
            background_system.unload()


engine = Engine()
