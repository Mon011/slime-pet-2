from pyray import *
from .scene import Scene
from config import *
from components import singleton, GameState
import ui_components.buttons as button
from ui_components import TextInput
from entities import slime_data
from entities.mood import Mood
import texture_resources as tex


class IntroductionScene(Scene):
    MAX_NAME_LENGTH = 10

    TITLE = "This is your new Slime!"
    TITLE_FONT_SIZE = 40
    MOOD_FONT_SIZE = 30
    LABEL_FONT_SIZE = 28
    COUNTER_FONT_SIZE = 20

    INPUT_WIDTH = 400
    INPUT_HEIGHT = 60
    INPUT_FONT_SIZE = 36

    BUTTON_WIDTH = 150
    BUTTON_HEIGHT = 60

    slime_sprite: Texture2D
    name_input: TextInput

    def load(self):
        self.slime_sprite = load_texture(tex.SLIME_SPRITE)
        self.name_input = TextInput(self.MAX_NAME_LENGTH)

    def render(self):
        clear_background(BLUE)

        draw_centered_text(self.TITLE, 80, self.TITLE_FONT_SIZE, BLACK)

        sprite_width = self.slime_sprite.width * Scale.QUADRUPLED
        sprite_height = self.slime_sprite.height * Scale.QUADRUPLED
        sprite_y = 150
        draw_texture_ex(
            self.slime_sprite,
            [(SCREEN_WIDTH - sprite_width) // 2, sprite_y],
            0,
            Scale.QUADRUPLED,
            WHITE,
        )

        mood = Mood(slime_data.mood).name.capitalize()
        draw_centered_text(
            "Mood: " + mood, sprite_y + sprite_height + 25, self.MOOD_FONT_SIZE, WHITE
        )

        draw_centered_text("Name your slime:", 360, self.LABEL_FONT_SIZE, BLACK)
        input_x = (SCREEN_WIDTH - self.INPUT_WIDTH) // 2
        input_y = 400
        self.name_input.render(
            input_x,
            input_y,
            self.INPUT_WIDTH,
            self.INPUT_HEIGHT,
            self.INPUT_FONT_SIZE,
            RAYWHITE,
            BLACK,
            BLACK,
        )

        counter = f"{len(self.name_input.text)}/{self.MAX_NAME_LENGTH}"
        draw_text(
            counter,
            input_x + self.INPUT_WIDTH - measure_text(counter, self.COUNTER_FONT_SIZE),
            input_y + self.INPUT_HEIGHT + 8,
            self.COUNTER_FONT_SIZE,
            BLACK,
        )

        name_written = self._get_name() != ""
        if name_written and is_key_pressed(KEY_ENTER):
            self._confirm_name()

        button.standard_button(
            (SCREEN_WIDTH - self.BUTTON_WIDTH) // 2,
            540,
            self.BUTTON_WIDTH,
            self.BUTTON_HEIGHT,
            2,
            GRAY,
            BLACK,
            "NEXT",
            get_font_default(),
            self._confirm_name,
            enabled=name_written,
        )

    def unload(self):
        unload_texture(self.slime_sprite)

    def _get_name(self) -> str:
        return self.name_input.text.strip()

    def _confirm_name(self):
        slime_data.name = self._get_name()
        navigate_to_park()


def draw_centered_text(text: str, y: int, font_size: int, color: Color):
    draw_text(
        text, (SCREEN_WIDTH - measure_text(text, font_size)) // 2, y, font_size, color
    )


def navigate_to_park():
    singleton.state = GameState.PARK
