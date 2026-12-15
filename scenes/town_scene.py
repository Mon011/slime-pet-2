from pyray import *
from .scene import Scene
from config import *
from components import singleton, GameState, Render
from entities import (
    Entity,
    create_pet_slime,
    SLIME_WIDTH,
    PET_SLIME_SCALE,
    SLIME_ANIMATION_FRAMES,
    SLIME_ANIMATION_SPEED,
)
import ui_components.buttons as button
import ui_components.alignment as alignment
import texture_resources as tex


class TownScene(Scene):
    background: Texture2D
    park_button: Texture2D
    map_button: Texture2D
    slime: Entity

    def load(self):
        self.background = load_texture(tex.TOWN_BACKGROUND)
        self.park_button = load_texture(tex.PARK_BUTTON)
        self.map_button = load_texture(tex.MAP_BUTTON)
        self.slime = self._add_slime()

    def render(self):
        clear_background(WHITE)
        draw_texture_ex(
            self.background, [0, 0], 0, Scale.QUADRUPLED, WHITE
        )  # TODO: Change background with proper scaling
        button.multiple_state_button(
            self.park_button,
            *alignment.bottom_left_corner(self.park_button, Scale.DOUBLED),
            Scale.DOUBLED,
            navigate_to_park
        )
        button.multiple_state_button(
            self.map_button,
            *alignment.bottom_right_corner(self.map_button, Scale.DOUBLED),
            Scale.DOUBLED,
            navigate_to_map
        )

    def unload(self):
        unload_texture(self.background)
        unload_texture(self.park_button)
        unload_texture(self.map_button)
        self._remove_slime()

    def _add_slime(self) -> Entity:
        x = (GAME_WIDTH - SLIME_WIDTH * PET_SLIME_SCALE) / 2
        y = GAME_HEIGHT * 0.75
        slime = create_pet_slime(x, y, self._play_slime_animation)
        singleton.state_data.entities.append(slime)
        return slime

    def _remove_slime(self):
        if self.slime in singleton.state_data.entities:
            singleton.state_data.entities.remove(self.slime)

    def _play_slime_animation(self):
        render = self.slime.get_component(Render)
        render.texture_path = tex.SLIME_ANIMATION
        render.is_animated = True
        render.frames = SLIME_ANIMATION_FRAMES
        render.animation_speed = SLIME_ANIMATION_SPEED
        render.animation_start_time = get_time()
        render.on_animation_end = self._stop_slime_animation

    def _stop_slime_animation(self):
        render = self.slime.get_component(Render)
        render.texture_path = tex.SLIME_SPRITE
        render.is_animated = False
        render.on_animation_end = None


def navigate_to_park():
    singleton.state = GameState.PARK


def navigate_to_map():
    singleton.state = GameState.MAP
