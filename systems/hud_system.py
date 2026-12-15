from .system import System
from components import singleton, GameState
from config import SCREEN_WIDTH, SCREEN_HEIGHT, MAX_HEALTHPOINTS, MAX_HUNGER
from entities import slime_data
from minigames import MINIGAMES
from pyray import *
import ui_components.bars as bar
import texture_resources as tex


class HudSystem(System):
    STATUS_BAR_STATES = (GameState.PARK, GameState.TOWN)

    money_bar_texture: Texture2D
    health_bar_logo: Texture2D
    hunger_bar_logo: Texture2D
    progress_bar_texture: Texture2D

    def __init__(self):
        self.money_bar_texture = None
        self.health_bar_logo = None
        self.hunger_bar_logo = None
        self.progress_bar_texture = None

    def load(self):
        self.money_bar_texture = load_texture(tex.MONEY_BAR)
        self.health_bar_logo = load_texture(tex.HEALTH_BAR_LOGO)
        self.hunger_bar_logo = load_texture(tex.HUNGER_BAR_LOGO)
        self.progress_bar_texture = load_texture_from_image(bar.progress_bar_image)

    def update(self):
        if singleton.state in self.STATUS_BAR_STATES:
            self._draw_status_bars()
        if singleton.state in MINIGAMES:
            self._draw_coin_counter()

    def unload(self):
        for texture in [
            self.money_bar_texture,
            self.health_bar_logo,
            self.hunger_bar_logo,
            self.progress_bar_texture,
        ]:
            if texture is not None:
                unload_texture(texture)
        self.money_bar_texture = None
        self.health_bar_logo = None
        self.hunger_bar_logo = None
        self.progress_bar_texture = None

    def _draw_status_bars(self):
        x = int(SCREEN_WIDTH * 0.65)
        bar.progress_bar(
            self.progress_bar_texture,
            self.health_bar_logo,
            x,
            int(SCREEN_HEIGHT * 0.05),
            slime_data.healthpoints,
            MAX_HEALTHPOINTS,
            RED,
        )
        bar.progress_bar(
            self.progress_bar_texture,
            self.hunger_bar_logo,
            x,
            int(SCREEN_HEIGHT * 0.13),
            slime_data.hunger,
            MAX_HUNGER,
            RED,
        )

    def _draw_coin_counter(self):
        coins = str(singleton.state_data.collected_coins)
        bar.value_bar(
            self.money_bar_texture,
            coins,
            int(SCREEN_WIDTH * 0.82),
            int(SCREEN_HEIGHT * 0.05),
            self.money_bar_texture.width * 3 // 2,
        )
