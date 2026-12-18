import sys
from pathlib import Path
from platformdirs import PlatformDirs

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))

dirs = PlatformDirs(appname="SlimePet2", appauthor="mono-dev")

SCREEN_HEIGHT = 720
SCREEN_WIDTH = 1280
TARGET_FPS = 60

GAME_WIDTH = 640
GAME_HEIGHT = 360
GAME_SCALE = SCREEN_WIDTH // GAME_WIDTH

BORDER_DOWN_MARGIN = 20

GAME_SAVE_FILE = dirs.user_data_path / "gamesave.json"
ITEMS_FILE = BASE_DIR / "data" / "items.json"

CHEST_CAPACITY = 36
MAX_HEALTHPOINTS = 100
MAX_HUNGER = 100

MINIGAME_SECONDS_PER_HUNGER = 5
HUNGER_LOSS_PER_INTERVAL = 1
GAME_OVER_HEALTH_LOSS = 2
HUNGRY_GAME_OVER_HEALTH_LOSS = 6
HUNGRY_THRESHOLD = 10
WEAK_HEALTH_THRESHOLD = 10


class Scale(int):
    DEFAULT = 1
    DOUBLED = 2
    TRIPLED = 3
    QUADRUPLED = 4
