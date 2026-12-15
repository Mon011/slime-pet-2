import threading
from exceptions import CoinAmountException
from entities import slime_data, Mood
from components import singleton, GameState
from config import MAX_HEALTHPOINTS, MAX_HUNGER


def on_threaded_event(function) -> threading.Thread:
    def wrapper(*args, **kwargs) -> threading.Thread:
        thread = threading.Thread(target=function, args=args, kwargs=kwargs)
        thread.start()
        return thread

    return wrapper


class Event:

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        pass


class OnCoinIncreaseEvent(Event):
    coin_amount: int

    def __init__(self, coin_amount):
        self.coin_amount = coin_amount
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        slime_data.coins += self.coin_amount


class OnCoinDecreaseEvent(Event):
    coin_amount: int

    def __init__(self, coin_amount):
        self.coin_amount = coin_amount
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        if slime_data.coins < self.coin_amount:
            raise CoinAmountException()
        else:
            slime_data.coins -= self.coin_amount


class OnHungerDecreaseEvent(Event):
    decrease_hunger_amount: int

    def __init__(self, decrease_hunger_amount):
        self.decrease_hunger_amount = decrease_hunger_amount
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        slime_data.hunger -= self.decrease_hunger_amount


class OnExitEvent(Event):
    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        singleton.exit_requested = True


class OnGameOverEvent(Event):
    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        singleton.state = GameState.GAME_OVER


class OnHealthChangeEvent(Event):
    amount: int

    def __init__(self, amount: int):
        self.amount = amount
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        slime_data.healthpoints = max(
            0, min(slime_data.healthpoints + self.amount, MAX_HEALTHPOINTS)
        )


class OnHungerChangeEvent(Event):
    amount: int

    def __init__(self, amount: int):
        self.amount = amount
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        slime_data.hunger = max(0, min(slime_data.hunger + self.amount, MAX_HUNGER))


class OnMoodChangeEvent(Event):
    new_mood: str

    def __init__(self, new_mood: str):
        self.new_mood = new_mood
        super().__init__()

    @on_threaded_event
    def on_trigger(self) -> threading.Thread:
        slime_data.mood = Mood[self.new_mood].value


def on_event(event: Event):
    thread = event.on_trigger()
    if thread is not None:
        thread.join()
