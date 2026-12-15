from pyray import *


class TextInput:
    CURSOR_BLINK_SECONDS = 0.5
    PADDING = 12

    text: str
    max_length: int
    active: bool

    def __init__(self, max_length: int, text: str = "", active: bool = True):
        self.text = text
        self.max_length = max_length
        self.active = active

    def render(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        font_size: int,
        fill_color: Color,
        border_color: Color,
        text_color: Color,
        line_thick: int = 2,
    ):
        rectangle = Rectangle(x, y, width, height)
        self._update_focus(rectangle)
        if self.active:
            self._read_keyboard()

        draw_rectangle_rec(rectangle, fill_color)
        draw_rectangle_lines_ex(
            rectangle, line_thick if not self.active else line_thick * 2, border_color
        )

        text_x = x + self.PADDING
        text_y = int(y + (height - font_size) / 2)
        draw_text(self.text, text_x, text_y, font_size, text_color)

        if self.active and int(get_time() / self.CURSOR_BLINK_SECONDS) % 2 == 0:
            cursor_x = text_x + measure_text(self.text, font_size) + 2
            draw_rectangle(cursor_x, text_y, 3, font_size, text_color)

    def _update_focus(self, rectangle: Rectangle):
        if is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
            self.active = check_collision_point_rec(get_mouse_position(), rectangle)

    def _read_keyboard(self):
        character = get_char_pressed()
        while character > 0:
            if 32 <= character <= 126 and len(self.text) < self.max_length:
                self.text += chr(character)
            character = get_char_pressed()

        if is_key_pressed(KEY_BACKSPACE) or is_key_pressed_repeat(KEY_BACKSPACE):
            self.text = self.text[:-1]
