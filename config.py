from pathlib import Path
from platformdirs import PlatformDirs

dirs = PlatformDirs(appname="SlimePet2", appauthor="mono-dev")

SCREEN_HEIGHT = 720
SCREEN_WIDTH = 1280
TARGET_FPS = 60

DEFAULT_TEXTURE_SCALE = 2

SLIME_TEXTURE_SCALE = 2
BUTTON_TEXTURE_SCALE = 2

BORDER_DOWN_MARGIN = 40

GAME_SAVE_FILE = dirs.user_data_path / "gamesave.json"
ITEMS_FILE = Path("data") / "items.json"

CHEST_CAPACITY = 36
MAX_HEALTHPOINTS = 100
MAX_HUNGER = 100

class Scale(int):
    DEFAULT = 1
    DOUBLED = 2
    TRIPLED = 3
    QUADRUPLED = 4
