import math
from pyray import *
from .scene import Scene
from config import *
from components import singleton, GameState
import ui_components.buttons as button
import texture_resources as tex
from events import on_event, OnExitEvent


class MenuScene(Scene):
    BANNER_SCALE = Scale.DOUBLED
    BANNER_Y = 20
    BANNER_BOB_AMPLITUDE = 8
    BANNER_BOB_SPEED = 2
    BUTTON_MARGIN = 30

    background: Texture2D
    banner: Texture2D
    play_button: Texture2D
    credits_button: Texture2D
    exit_button: Texture2D

    def load(self):
        self.background = load_texture(tex.MAIN_MENU_BACKGROUND)
        self.banner = load_texture(tex.BANNER)
        self.play_button = load_texture(tex.PLAY_BUTTON)
        self.credits_button = load_texture(tex.CREDITS_BUTTON)
        self.exit_button = load_texture(tex.EXIT_BUTTON)

    def render(self):
        draw_texture_ex(self.background, [0, 0], 0, Scale.QUADRUPLED, WHITE)
        draw_texture_ex(self.banner, self._banner_position(), 0, self.BANNER_SCALE, WHITE)
        button.multiple_state_button(
            self.play_button,
            SCREEN_WIDTH // 2 - self.play_button.width // 2,
            SCREEN_HEIGHT // 2,
            Scale.DEFAULT,
            navigate_to_next_scene,
        )
        button.multiple_state_button(
            self.credits_button,
            SCREEN_WIDTH // 2 - self.credits_button.width // 2,
            SCREEN_HEIGHT // 2 + self.credits_button.height // 3 + self.BUTTON_MARGIN,
            Scale.DEFAULT,
            navigate_to_credits,
        )
        button.multiple_state_button(
            self.exit_button,
            SCREEN_WIDTH // 2 - self.exit_button.width // 2,
            SCREEN_HEIGHT // 2
            + self.exit_button.height // 3 * 2
            + self.BUTTON_MARGIN * 2,
            Scale.DEFAULT,
            exit,
        )

    def _banner_position(self):
        x = SCREEN_WIDTH // 2 - self.banner.width * self.BANNER_SCALE // 2
        offset = math.sin(get_time() * self.BANNER_BOB_SPEED) * self.BANNER_BOB_AMPLITUDE
        return [x, self.BANNER_Y + round(offset)]

    def unload(self):
        unload_texture(self.background)
        unload_texture(self.banner)
        unload_texture(self.play_button)
        unload_texture(self.credits_button)
        unload_texture(self.exit_button)


def navigate_to_next_scene():
    if singleton.initial_game:
        singleton.state = GameState.INTRODUCTION
    else:
        singleton.state = GameState.PARK


def navigate_to_credits():
    singleton.state = GameState.CREDITS


def exit():
    on_event(OnExitEvent())
