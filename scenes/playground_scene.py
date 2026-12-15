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

    def load(self):
        self.map_button = load_texture(tex.MAP_BUTTON)

    def render(self):
        clear_background(DARKGRAY)
        if slime_data.hunger <= 0:
            self._draw_hungry_message()
        else:
            button.standard_button(int(SCREEN_WIDTH * 0.10), int(SCREEN_HEIGHT * 0.1), 150 * Scale.DOUBLED, 60 * Scale.DOUBLED, 2, GRAY, BLACK, "Floppy Slime", get_font_default(), lambda: navigate_to(GameState.FLOOPY_BIRD))
            button.standard_button(int(SCREEN_WIDTH * 0.60), int(SCREEN_HEIGHT * 0.1), 150 * Scale.DOUBLED, 60 * Scale.DOUBLED, 2, GRAY, BLACK, "Wheel Race", get_font_default(), lambda: navigate_to(GameState.WHEEL_RACE))
            button.standard_button(int(SCREEN_WIDTH * 0.10), int(SCREEN_HEIGHT * 0.35), 150 * Scale.DOUBLED, 60 * Scale.DOUBLED, 2, GRAY, BLACK, "Slime Shot", get_font_default(), lambda: navigate_to(GameState.SLIME_SHOT))
        button.multiple_state_button(self.map_button, *alignment.bottom_right_corner(self.map_button, Scale.DOUBLED), Scale.DOUBLED, navigate_to_map)

    def _draw_hungry_message(self):
        lines = ["Your slime is hungry and he's getting weak..."]
        for i, line in enumerate(lines):
            width = measure_text(line, 32)
            draw_text(line, (SCREEN_WIDTH - width) // 2, int(SCREEN_HEIGHT * 0.35) + i * 44, 32, RED)

    def unload(self):
        unload_texture(self.map_button)

    def map_view():
        pass

def navigate_to_map():
    singleton.state = GameState.MAP

