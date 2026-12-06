from components import GameState
from .minigame import Minigame, navigate_to
from .floopy_bird import FloopyBird
from .wheel_race import WheelRace
from .slime_shot import SlimeShot

MINIGAMES = {
    GameState.FLOOPY_BIRD: FloopyBird,
    GameState.WHEEL_RACE: WheelRace,
    GameState.SLIME_SHOT: SlimeShot,
}

