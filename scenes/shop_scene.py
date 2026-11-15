from pyray import *
from .scene import Scene
from config import *
from components import singleton, GameState
from entities import slime_data, item_catalog, Item
from events import on_event
from systems.item_management_system import OnItemBuyEvent, can_afford, is_chest_full
import ui_components.buttons as button
import ui_components.bars as bar
import ui_components.items as items_ui
import texture_resources as tex

class ShopScene(Scene):
    SLOT_COUNT = 8
    SLOT_COLUMNS = 4
    
    BACKGROUND_SCALE = Scale.QUADRUPLED
    SLOT_X = 116
    SLOT_Y = [60, 99]
    SLOT_PITCH_X = 34
    SLOT_WIDTH = 32
    SLOT_HEIGHT = 30

    ITEM_SCALE = Scale.QUADRUPLED
    ITEM_TOP_MARGIN = 12

    COIN_SCALE = Scale.DOUBLED
    COST_FONT_SIZE = 24

    INFO_PANEL = Rectangle(40, 572, 940, 128)
    INFO_PADDING = 16
    
    MESSAGE_SECONDS = 2.0

    background: Texture2D
    map_button: Texture2D
    health_bar_logo: Texture2D
    hunger_bar_logo: Texture2D
    progress_bar_texture: Texture2D
    money_bar_texture: Texture2D
    coin_texture: Texture2D
    item_textures: dict
    shop_items: list
    message: str
    message_until: float

    def load(self):
        self.background = load_texture(tex.SHOP_BACKGROUND)
        self.map_button = load_texture(tex.MAP_BUTTON)
        self.health_bar_logo = load_texture(tex.HEALTH_BAR_LOGO)
        self.hunger_bar_logo = load_texture(tex.HUNGER_BAR_LOGO)
        self.progress_bar_texture = load_texture_from_image(bar.progress_bar_image)
        self.money_bar_texture = load_texture(tex.MONEY_BAR)
        self.coin_texture = load_texture(tex.COIN)
        self.shop_items = item_catalog.items[:self.SLOT_COUNT]
        self.item_textures = items_ui.load_item_textures(self.shop_items)
        self.message = ""
        self.message_until = 0.0

    def render(self):
        clear_background(WHITE)
        draw_texture_ex(self.background, [0, 0], 0, self.BACKGROUND_SCALE, WHITE) #TODO: Change background with proper scaling

        hovered_item = None
        for index, item in enumerate(self.shop_items):
            slot = self._get_slot_rectangle(index)
            if items_ui.is_hovered(slot):
                hovered_item = item
                items_ui.draw_highlight(slot)
            self._draw_item(item, slot)

        if hovered_item is not None:
            self._draw_item_info(hovered_item)
            if is_mouse_button_released(MOUSE_BUTTON_LEFT):
                self._buy(hovered_item)
        elif get_time() < self.message_until:
            self._draw_message()

        button.multiple_state_button(self.map_button, int(SCREEN_WIDTH * 0.80), int(SCREEN_HEIGHT * 0.75), Scale.DOUBLED, navigate_to_map)
        bar.value_bar(self.money_bar_texture, str(slime_data.coins), int(SCREEN_WIDTH * 0.82), int(SCREEN_HEIGHT * 0.05), self.money_bar_texture.width * 3 // 2)

    def unload(self):
        unload_texture(self.background)
        unload_texture(self.map_button)
        unload_texture(self.health_bar_logo)
        unload_texture(self.hunger_bar_logo)
        unload_texture(self.progress_bar_texture)
        unload_texture(self.money_bar_texture)
        unload_texture(self.coin_texture)
        items_ui.unload_item_textures(self.item_textures)

    def _get_slot_rectangle(self, index: int) -> Rectangle:
        column = index % self.SLOT_COLUMNS
        row = index // self.SLOT_COLUMNS
        return Rectangle(
            (self.SLOT_X + column * self.SLOT_PITCH_X) * self.BACKGROUND_SCALE,
            self.SLOT_Y[row] * self.BACKGROUND_SCALE,
            self.SLOT_WIDTH * self.BACKGROUND_SCALE,
            self.SLOT_HEIGHT * self.BACKGROUND_SCALE,
        )

    def _draw_item(self, item: Item, slot: Rectangle):
        center_x = slot.x + slot.width / 2
        texture = self.item_textures[item.id]
        item_y = slot.y + self.ITEM_TOP_MARGIN
        items_ui.draw_texture_centered(texture, center_x, item_y, self.ITEM_SCALE)

        cost = str(item.cost)
        coin_size = self.coin_texture.width * self.COIN_SCALE
        cost_width = coin_size + 6 + measure_text(cost, self.COST_FONT_SIZE)
        cost_x = int(center_x - cost_width / 2)
        cost_y = int(item_y + texture.height * self.ITEM_SCALE + 4)
        draw_texture_ex(self.coin_texture, [cost_x, cost_y], 0, self.COIN_SCALE, WHITE)
        cost_color = WHITE if can_afford(item) else RED
        draw_text(cost, cost_x + coin_size + 6, cost_y + (coin_size - self.COST_FONT_SIZE) // 2, self.COST_FONT_SIZE, cost_color)

    def _draw_item_info(self, item: Item):
        if not can_afford(item):
            status = ("Not enough coins", RED)
        elif is_chest_full():
            status = (f"Your chest is full ({CHEST_CAPACITY}/{CHEST_CAPACITY})", RED)
        else:
            status = (f"Click to buy  -  in chest: {len(slime_data.inventory)}/{CHEST_CAPACITY}", GREEN)

        items_ui.draw_panel(self.INFO_PANEL)
        items_ui.draw_text_lines([
            (f"{item.name}  -  {item.cost} coins", 28, GOLD),
            (item.description, 20, WHITE),
            ("Effects: " + item.effects_description(), 20, SKYBLUE),
            (status[0], 20, status[1]),
        ], int(self.INFO_PANEL.x + self.INFO_PADDING), int(self.INFO_PANEL.y + self.INFO_PADDING - 4), 6)

    def _draw_message(self):
        items_ui.draw_panel(self.INFO_PANEL)
        font_size = 28
        x = int(self.INFO_PANEL.x + (self.INFO_PANEL.width - measure_text(self.message, font_size)) / 2)
        y = int(self.INFO_PANEL.y + (self.INFO_PANEL.height - font_size) / 2)
        draw_text(self.message, x, y, font_size, WHITE)

    def _buy(self, item: Item):
        items_before = len(slime_data.inventory)
        on_event(OnItemBuyEvent(item))
        if len(slime_data.inventory) > items_before:
            self._show_message(f"{item.name} added to your chest!")

    def _show_message(self, message: str):
        self.message = message
        self.message_until = get_time() + self.MESSAGE_SECONDS

def navigate_to_map():
    singleton.state = GameState.MAP
