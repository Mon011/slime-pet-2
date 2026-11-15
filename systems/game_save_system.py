from .system import System
from config import GAME_SAVE_FILE
import json
from components import singleton
from entities import slime_data
from datetime import datetime, timedelta

class GameSaveSystem(System):
    AUTOSAVE_INTERVAL = timedelta(minutes=5)

    def load(self):
        try:
            GAME_SAVE_FILE.parent.mkdir(parents=True, exist_ok=True)
            file = open(GAME_SAVE_FILE, "r")
            json_data = json.load(file)
            slime_data.deserialize(json_data)
            singleton.initial_game = False
            file.close()
        except:
            singleton.initial_game = True


    def update(self):
        if datetime.now() - slime_data.last_sync_datetime >= self.AUTOSAVE_INTERVAL:
            self._save_game()

    def unload(self):
        self._save_game()

    def _save_game(self):
        slime_data.last_sync_datetime = datetime.now()

        with open(GAME_SAVE_FILE, "w") as file:
            json.dump(slime_data.serialize(), file, indent=4)


