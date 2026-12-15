from pyray import *
import texture_resources as tex

PANEL_BACKGROUND = Color(20, 14, 20, 215)
PANEL_BORDER = Color(235, 195, 60, 255)
HIGHLIGHT_BORDER = Color(255, 220, 80, 255)


def load_item_textures(items: list) -> dict:
    return {item.id: load_texture(tex.item_sprite(item.sprite_name)) for item in items}


def unload_item_textures(textures: dict):
    for texture in textures.values():
        unload_texture(texture)
    textures.clear()


def draw_panel(rectangle: Rectangle):
    draw_rectangle_rec(rectangle, PANEL_BACKGROUND)
    draw_rectangle_lines_ex(rectangle, 3, PANEL_BORDER)


def draw_highlight(rectangle: Rectangle):
    draw_rectangle_rec(rectangle, fade(WHITE, 0.15))
    draw_rectangle_lines_ex(rectangle, 3, HIGHLIGHT_BORDER)


def draw_texture_centered(texture: Texture2D, center_x: float, y: float, scale: float):
    draw_texture_ex(texture, [center_x - texture.width * scale / 2, y], 0, scale, WHITE)


def draw_text_lines(lines: list, x: int, y: int, line_spacing: int = 8):
    for text, font_size, color in lines:
        draw_text(text, x, y, font_size, color)
        y += font_size + line_spacing


def is_hovered(rectangle: Rectangle) -> bool:
    return check_collision_point_rec(get_mouse_position(), rectangle)
