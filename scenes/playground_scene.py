from pyray import *
from .scene import Scene
from config import *
from components import singleton, GameState
import ui_components.buttons as button
import ui_components.alignment as alignment
import ui_components.bars as bar
from minigames import navigate_to
import texture_resources as tex
from entities import slime_data


class PlaygroundScene(Scene):
    map_button: Texture2D
    GAME_BUTTON_WIDTH = 400
    GAME_BUTTON_HEIGHT = 160
    GAME_BUTTON_GAP = 60

    def load(self):
        self.map_button = load_texture(tex.MAP_BUTTON)

    def render(self):
        clear_background(DARKGRAY)
        if slime_data.hunger <= 0:
            self._draw_message("Your slime is hungry and he's getting weak...")
        elif slime_data.healthpoints < WEAK_HEALTH_THRESHOLD:
            self._draw_message("Your slime is too weak to play. Heal it first.")
        else:
            top_y = int(SCREEN_HEIGHT * 0.15)
            bottom_y = top_y + self.GAME_BUTTON_HEIGHT + self.GAME_BUTTON_GAP
            row_width = self.GAME_BUTTON_WIDTH * 2 + self.GAME_BUTTON_GAP
            left_x = (SCREEN_WIDTH - row_width) // 2
            right_x = left_x + self.GAME_BUTTON_WIDTH + self.GAME_BUTTON_GAP
            center_x = (SCREEN_WIDTH - self.GAME_BUTTON_WIDTH) // 2
            button.standard_button(
                left_x,
                top_y,
                self.GAME_BUTTON_WIDTH,
                self.GAME_BUTTON_HEIGHT,
                2,
                GRAY,
                BLACK,
                "Floppy Slime",
                get_font_default(),
                lambda: navigate_to(GameState.FLOOPY_BIRD),
            )
            button.standard_button(
                right_x,
                top_y,
                self.GAME_BUTTON_WIDTH,
                self.GAME_BUTTON_HEIGHT,
                2,
                GRAY,
                BLACK,
                "Wheel Race",
                get_font_default(),
                lambda: navigate_to(GameState.WHEEL_RACE),
            )
            button.standard_button(
                center_x,
                bottom_y,
                self.GAME_BUTTON_WIDTH,
                self.GAME_BUTTON_HEIGHT,
                2,
                GRAY,
                BLACK,
                "Slime Shot",
                get_font_default(),
                lambda: navigate_to(GameState.SLIME_SHOT),
            )
        button.multiple_state_button(
            self.map_button,
            *alignment.bottom_right_corner(self.map_button, Scale.DOUBLED),
            Scale.DOUBLED,
            navigate_to_map
        )

    def _draw_message(self, message: str):
        width = measure_text(message, 32)
        draw_text(
            message, (SCREEN_WIDTH - width) // 2, int(SCREEN_HEIGHT * 0.35), 32, RED
        )

    def unload(self):
        unload_texture(self.map_button)

    def map_view():
        pass


def navigate_to_map():
    singleton.state = GameState.MAP
