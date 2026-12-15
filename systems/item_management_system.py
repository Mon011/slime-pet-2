import threading
from .system import System
from config import ITEMS_FILE, CHEST_CAPACITY
from entities import slime_data, item_catalog, Item
from events import (
    Event,
    on_event,
    on_threaded_event,
    OnCoinDecreaseEvent,
    OnHealthChangeEvent,
    OnHungerChangeEvent,
    OnMoodChangeEvent,
)


class ItemManagementSystem(System):
    def load(self):
        item_catalog.load(ITEMS_FILE)
        self._remove_unknown_items()

    def update(self):
        pass

    def unload(self):
        pass

    def _remove_unknown_items(self):
        known_items = [
            item_id
            for item_id in slime_data.inventory
            if item_catalog.get(item_id) is not None
        ]
        slime_data.inventory[:] = known_items[:CHEST_CAPACITY]


def is_chest_full() -> bool:
    return len(slime_data.inventory) >= CHEST_CAPACITY


def can_afford(item: Item) -> bool:
    return slime_data.coins >= item.cost


def can_buy(item: Item) -> bool:
    return can_afford(item) and not is_chest_full()


class OnItemBuyEvent(Event):
    item: Item

    def __init__(self, item: Item):
        self.item = item
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        if not can_buy(self.item):
            return
        on_event(OnCoinDecreaseEvent(self.item.cost))
        slime_data.inventory.append(self.item.id)


class OnItemUseEvent(Event):
    slot_index: int

    def __init__(self, slot_index: int):
        self.slot_index = slot_index
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        if not 0 <= self.slot_index < len(slime_data.inventory):
            return

        item = item_catalog.get(slime_data.inventory.pop(self.slot_index))
        if item is None:
            return

        if item.healthpoints != 0:
            on_event(OnHealthChangeEvent(item.healthpoints))
        if item.hunger != 0:
            on_event(OnHungerChangeEvent(item.hunger))
        if item.mood_change:
            on_event(OnMoodChangeEvent(item.new_mood))
