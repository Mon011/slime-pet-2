from .system import System
from components import *
from entities import Entity
from pyray import *
from config import GAME_HEIGHT, GAME_SCALE, BORDER_DOWN_MARGIN

class ControlSystem(System):

    BASE_JUMP_POWER = 350

    def load(self):
        pass

    def update(self):
        for entity in singleton.state_data.entities:
            controllable = entity.get_component(Controllable)
            if controllable is not None:
                self._move(entity, controllable)
                self._include_gravity_force(entity, controllable)

        self._handle_clicks()

    def unload(self):
        pass

    def _handle_clicks(self):
        if not is_mouse_button_released(MOUSE_BUTTON_LEFT):
            return

        mouse = self._get_game_mouse_position()
        for entity in list(singleton.state_data.entities):
            clickable = entity.get_component(Clickable)
            if clickable is None:
                continue

            hitbox = self._get_hitbox_rectangle(entity)
            if hitbox is not None and check_collision_point_rec(mouse, hitbox):
                clickable.on_click()

    def _get_game_mouse_position(self) -> Vector2:
        mouse = get_mouse_position()
        return Vector2(mouse.x / GAME_SCALE, mouse.y / GAME_SCALE)

    def _get_hitbox_rectangle(self, entity: Entity) -> Rectangle:
        hitbox = entity.get_component(Hitbox)
        position = entity.get_component(Position)
        if hitbox is None or position is None:
            return None

        return Rectangle(
            position.x + hitbox.rectangle.x,
            position.y + hitbox.rectangle.y,
            hitbox.rectangle.width,
            hitbox.rectangle.height,
        )

    def _move(self, entity: Entity, controllable: Controllable):
        position = entity.get_component(Position)
        movement = entity.get_component(Movement)

        if position is None:
            return

        if movement is not None:
            if controllable.up and is_key_down(KEY_W):
                position.y -= movement.speed
            if controllable.down and is_key_down(KEY_S):
                position.y += movement.speed
            if controllable.left and is_key_down(KEY_A):
                position.x -= movement.speed
            if controllable.right and is_key_down(KEY_D) and not self._exceeds_border_down(entity):
                position.x += movement.speed
        if controllable.jump and not controllable.is_falling and is_key_down(KEY_SPACE):
            movement.jump_force = -self.BASE_JUMP_POWER
            controllable.is_falling = True

        #TODO: Organize jump forces & other variables

        if controllable.jump and controllable.is_falling:
            delta = get_frame_time()
            position.y += movement.jump_force * delta #TODO: Assign jump force parameter later
            movement.jump_force += 600 * delta
        elif not controllable.jump and controllable.is_falling:
            position.y += 2.5 # TODO: Put to variable



    def _include_gravity_force(self, entity: Entity, controllable: Controllable):
        if entity.has_component(Gravity):
            movement = entity.get_component(Movement)
            if not self._exceeds_border_down(entity):
                controllable.is_falling = True
            else:
                movement.jump_force = 0
                controllable.is_falling = False
                

    def _exceeds_border_down(self, entity: Entity) -> bool:
        position = entity.get_component(Position)
        grounds = self._get_grounds()
        if not grounds:
            return position.y >= GAME_HEIGHT - BORDER_DOWN_MARGIN

        bottom = self._get_bottom(entity)
        return any(bottom >= self._get_top(ground) for ground in grounds)

    def _get_grounds(self) -> list[Entity]:
        return [e for e in singleton.state_data.entities if e.has_component(Ground)]

    def _get_top(self, entity: Entity) -> float:
        position = entity.get_component(Position)
        hitbox = entity.get_component(Hitbox)
        if hitbox is None:
            return position.y
        return position.y + hitbox.rectangle.y

    def _get_bottom(self, entity: Entity) -> float:
        hitbox = entity.get_component(Hitbox)
        if hitbox is None:
            return entity.get_component(Position).y
        return self._get_top(entity) + hitbox.rectangle.height
