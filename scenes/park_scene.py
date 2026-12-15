from pyray import *
from .scene import Scene
from config import *
from components import singleton, GameState, Render
import ui_components.buttons as button
import ui_components.alignment as alignment
import ui_components.items as items_ui
from entities import (
    Entity,
    slime_data,
    item_catalog,
    create_pet_slime,
    SLIME_WIDTH,
    PET_SLIME_SCALE,
    SLIME_ANIMATION_FRAMES,
    SLIME_ANIMATION_SPEED,
)
from events import on_event
from systems.item_management_system import OnItemUseEvent
import texture_resources as tex


class ParkScene(Scene):
    CHEST_SCALE = 6
    CHEST_X = 60

    CHEST_COLUMNS = 9
    CHEST_ROWS = CHEST_CAPACITY // CHEST_COLUMNS
    CELL_SIZE = 56
    CELL_GAP = 6
    ITEM_SCALE = Scale.TRIPLED
    PANEL_PADDING = 16
    HEADER_HEIGHT = 36
    FOOTER_HEIGHT = 64

    background: Texture2D
    town_button: Texture2D
    back_button: Texture2D
    chest_texture: Texture2D
    item_textures: dict
    chest_open: bool
    slime: Entity

    def load(self):
        self.background = load_texture(tex.PARK_BACKGROUND)
        self.town_button = load_texture(tex.TOWN_BUTTON)
        self.back_button = load_texture(tex.BACK_BUTTON)
        self.chest_texture = load_texture(tex.CHEST)
        self.item_textures = items_ui.load_item_textures(item_catalog.items)
        self.chest_open = False
        self.slime = self._add_slime()

    def render(self):
        draw_texture_ex(self.background, [0, 0], 0, 1, WHITE)
        button.multiple_state_button(
            self.town_button,
            *alignment.bottom_right_corner(self.town_button, Scale.DOUBLED),
            Scale.DOUBLED,
            navigate_to_town,
        )
        button.multiple_state_button(
            self.back_button,
            *alignment.bottom_left_corner(self.back_button, Scale.TRIPLED),
            Scale.TRIPLED,
            navigate_to_menu,
        )
        self._render_chest()

    def unload(self):
        unload_texture(self.background)
        unload_texture(self.town_button)
        unload_texture(self.back_button)
        unload_texture(self.chest_texture)
        items_ui.unload_item_textures(self.item_textures)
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

    def _render_chest(self):
        chest = self._get_chest_rectangle()
        panel = self._get_panel_rectangle(chest)

        self.chest_open = items_ui.is_hovered(chest) or (
            self.chest_open and items_ui.is_hovered(panel)
        )

        draw_texture_ex(
            self.chest_texture, [chest.x, chest.y], 0, self.CHEST_SCALE, WHITE
        )
        if self.chest_open:
            self._render_chest_panel(panel)

    def _render_chest_panel(self, panel: Rectangle):
        items_ui.draw_panel(panel)
        inner_x = int(panel.x + self.PANEL_PADDING)
        draw_text(
            f"Chest  {len(slime_data.inventory)}/{CHEST_CAPACITY}",
            inner_x,
            int(panel.y + self.PANEL_PADDING),
            24,
            GOLD,
        )

        hovered_index = None
        for index in range(CHEST_CAPACITY):
            cell = self._get_cell_rectangle(panel, index)
            draw_rectangle_rec(cell, fade(WHITE, 0.08))
            draw_rectangle_lines_ex(cell, 1, fade(WHITE, 0.25))

            if index >= len(slime_data.inventory):
                continue
            if items_ui.is_hovered(cell):
                hovered_index = index
                items_ui.draw_highlight(cell)

            item = item_catalog.get(slime_data.inventory[index])
            texture = self.item_textures[item.id]
            item_y = cell.y + (cell.height - texture.height * self.ITEM_SCALE) / 2
            items_ui.draw_texture_centered(
                texture, cell.x + cell.width / 2, item_y, self.ITEM_SCALE
            )

        footer_y = int(
            panel.y + panel.height - self.PANEL_PADDING - self.FOOTER_HEIGHT + 8
        )
        if hovered_index is not None:
            item = item_catalog.get(slime_data.inventory[hovered_index])
            items_ui.draw_text_lines(
                [
                    (f"{item.name}: {item.effects_description()}", 20, WHITE),
                    ("Click to use", 20, GREEN),
                ],
                inner_x,
                footer_y,
            )
            if is_mouse_button_released(MOUSE_BUTTON_LEFT):
                on_event(OnItemUseEvent(hovered_index))
        elif len(slime_data.inventory) == 0:
            draw_text("Your chest is empty.", inner_x, footer_y, 20, LIGHTGRAY)
        else:
            draw_text("Hover an item to see details.", inner_x, footer_y, 20, LIGHTGRAY)

    def _get_chest_rectangle(self) -> Rectangle:
        width = self.chest_texture.width * self.CHEST_SCALE
        height = self.chest_texture.height * self.CHEST_SCALE
        return Rectangle(self.CHEST_X, int(SCREEN_HEIGHT * 0.75), width, height)

    def _get_panel_rectangle(self, chest: Rectangle) -> Rectangle:
        grid_width = (
            self.CHEST_COLUMNS * self.CELL_SIZE
            + (self.CHEST_COLUMNS - 1) * self.CELL_GAP
        )
        grid_height = (
            self.CHEST_ROWS * self.CELL_SIZE + (self.CHEST_ROWS - 1) * self.CELL_GAP
        )
        width = grid_width + self.PANEL_PADDING * 2
        height = (
            self.PANEL_PADDING * 2
            + self.HEADER_HEIGHT
            + grid_height
            + self.FOOTER_HEIGHT
        )
        return Rectangle(chest.x, chest.y - height, width, height)

    def _get_cell_rectangle(self, panel: Rectangle, index: int) -> Rectangle:
        column = index % self.CHEST_COLUMNS
        row = index // self.CHEST_COLUMNS
        return Rectangle(
            panel.x + self.PANEL_PADDING + column * (self.CELL_SIZE + self.CELL_GAP),
            panel.y
            + self.PANEL_PADDING
            + self.HEADER_HEIGHT
            + row * (self.CELL_SIZE + self.CELL_GAP),
            self.CELL_SIZE,
            self.CELL_SIZE,
        )


def navigate_to_town():
    singleton.state = GameState.TOWN


def navigate_to_menu():
    singleton.state = GameState.MENU
