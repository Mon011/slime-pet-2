from __future__ import annotations
import json
from .mood import Mood


class Item:
    id: int
    name: str
    description: str
    healthpoints: int
    hunger: int
    mood_change: bool
    new_mood: str
    sprite_name: str
    cost: int

    def __init__(
        self,
        id: int,
        name: str,
        description: str,
        healthpoints: int,
        hunger: int,
        mood_change: bool,
        new_mood: str,
        sprite_name: str,
        cost: int,
    ):
        self.id = id
        self.name = name
        self.description = description
        self.healthpoints = healthpoints
        self.hunger = hunger
        self.mood_change = mood_change
        self.new_mood = new_mood
        self.sprite_name = sprite_name
        self.cost = cost

    @staticmethod
    def deserialize(data: dict) -> Item:
        item = Item(
            id=data["id"],
            name=data["name"],
            description=data["description"],
            healthpoints=data["healthpoints"],
            hunger=data["hunger"],
            mood_change=data["mood_change"],
            new_mood=data["new_mood"],
            sprite_name=data["sprite_name"],
            cost=data["cost"],
        )
        if item.mood_change:
            Mood[item.new_mood]
        return item

    def effects_description(self) -> str:
        effects = []
        if self.hunger != 0:
            effects.append(f"{self.hunger:+} hunger")
        if self.healthpoints != 0:
            effects.append(f"{self.healthpoints:+} health")
        if self.mood_change:
            effects.append("mood: " + self.new_mood.capitalize())
        return ", ".join(effects) if effects else "No effect"


class ItemCatalog:
    items: list[Item]

    def __init__(self):
        self.items = []

    def load(self, path):
        with open(path, "r") as file:
            self.items = [Item.deserialize(data) for data in json.load(file)]

    def get(self, item_id: int) -> Item | None:
        for item in self.items:
            if item.id == item_id:
                return item
        return None


item_catalog = ItemCatalog()  # TODO: Change to database-like structure
