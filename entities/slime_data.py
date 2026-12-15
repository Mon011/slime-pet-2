import typing
from .mood import Mood
from pyray import *

# from pathlib import Path
import random
from datetime import datetime
import json
from config import CHEST_CAPACITY


class SlimeData:
    name: str
    healthpoints: int
    hunger: int
    coins: int
    mood: Mood
    last_sync_datetime: datetime
    inventory: list[int]

    def __init__(self):
        self.healthpoints = 100
        self.hunger = 100
        self.coins = 10
        self.mood = Mood(random.randint(1, 3)).value
        self.name = "Slime"
        self.last_sync_datetime = datetime.now()
        self.inventory = []

    def serialize(self) -> dict:
        return {
            "name": self.name,
            "healthpoints": self.healthpoints,
            "hunger": self.hunger,
            "coins": self.coins,
            "mood": Mood(self.mood).value,
            "last_sync_datetime": self.last_sync_datetime.isoformat(),
            "inventory": list(self.inventory),
        }

    def deserialize(self, data):
        self.healthpoints = data["healthpoints"]
        self.hunger = data["hunger"]
        self.coins = data["coins"]
        self.mood = Mood(data["mood"])
        self.name = data["name"]
        self.last_sync_datetime = datetime.fromisoformat(data["last_sync_datetime"])
        self.inventory = list(data.get("inventory", []))[:CHEST_CAPACITY]


slime_data = SlimeData()
