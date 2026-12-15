from .system import System
from components import *
from config import GAME_WIDTH, GAME_HEIGHT, GAME_SCALE
from pyray import *


class RenderSystem(System):
    textures: dict
    target: RenderTexture

    def __init__(self):
        self.textures = {}
        self.target = None

    def load(self):
        self.target = load_render_texture(GAME_WIDTH, GAME_HEIGHT)

    def update(self):
        begin_texture_mode(self.target)
        clear_background(BLANK)
        self._render_entities()
        end_texture_mode()

        self._render_to_screen()

    def _is_collected(self, entity) -> bool:
        collectible = entity.get_component(Collectible)
        return collectible is not None and collectible.collected

    def _render_entities(self):
        used_textures = set()

        for entity in singleton.state_data.entities:
            render = entity.get_component(Render)
            position = entity.get_component(Position)
            if render is None or position is None or self._is_collected(entity):
                continue

            if render.radius is not None:
                self.render_circle(render, position)
            elif render.texture_path is None:
                self.render_rectangle(render, position)
            else:
                self.render_entity(render, position)
                used_textures.add(render.texture_path)

        self._unload_unused_textures(used_textures)

    def render_entity(self, render: Render, position: Position):
        if render.is_animated and self._is_animation_finished(render):
            render.on_animation_end()

        texture = self.get_texture(render.texture_path)

        if render.is_animated:
            elapsed = get_time() - render.animation_start_time
            current_frame = int(elapsed * render.animation_speed) % render.frames
            frame_width = texture.width / render.frames
            source = Rectangle(
                current_frame * texture.width / render.frames,
                0,
                frame_width,
                texture.height,
            )
        else:
            source = render.source_rectangle
            if source is None:
                source = Rectangle(0, 0, texture.width, texture.height)

        width = abs(source.width) * render.scale
        height = abs(source.height) * render.scale

        origin = Vector2(width / 2, height / 2)
        destination = Rectangle(
            position.x + origin.x, position.y + origin.y, width, height
        )

        draw_texture_pro(
            texture,
            source,
            destination,
            origin,
            render.rotation,
            render.color if render.color is not None else WHITE,
        )

    def _is_animation_finished(self, render: Render) -> bool:
        if render.on_animation_end is None:
            return False
        duration = render.frames / render.animation_speed
        return get_time() - render.animation_start_time >= duration

    def render_rectangle(self, render: Render, position: Position):
        rectangle = render.source_rectangle
        draw_rectangle_rec(
            Rectangle(
                position.x + rectangle.x,
                position.y + rectangle.y,
                rectangle.width,
                rectangle.height,
            ),
            render.color,
        )

    def render_circle(self, render: Render, position: Position):
        center = Vector2(position.x + render.radius, position.y + render.radius)
        draw_ring(
            center,
            render.radius - render.thickness,
            render.radius,
            0,
            360,
            64,
            render.color,
        )

    def _render_to_screen(self):
        source = Rectangle(0, 0, GAME_WIDTH, -GAME_HEIGHT)
        destination = Rectangle(0, 0, GAME_WIDTH * GAME_SCALE, GAME_HEIGHT * GAME_SCALE)
        draw_texture_pro(
            self.target.texture, source, destination, Vector2(0, 0), 0, WHITE
        )

    def get_texture(self, path: str) -> Texture:
        if path not in self.textures:
            self.textures[path] = load_texture(path)
        return self.textures[path]

    def _unload_unused_textures(self, used_textures: set):
        for path in [p for p in self.textures if p not in used_textures]:
            unload_texture(self.textures.pop(path))

    def unload(self):
        for texture in self.textures.values():
            unload_texture(texture)
        self.textures.clear()

        if self.target is not None:
            unload_render_texture(self.target)
            self.target = None
