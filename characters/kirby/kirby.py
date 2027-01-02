from characters.kirby import input as kirby_input
from characters.kirby import animations
from characters.common import physics


class Kirby:
    def __init__(self, screen_width):
        self.x = 120.0
        self.y = 423.0
        self.screen_width = screen_width
        self.ground_y = 423.0
        self.direction = 1

        self.vx = 0.0
        self.vy = 0.0
        self.ax = 0.0
        self.gravity = 0.554
        self.ay = 0
        self.land_friction = 0.2
        self.air_friction = 0.1

        self.walk_max_speed = 4.0
        self.walk_accel = 1.0

        self.is_dashing = False
        self.dash_max_speed = 6.2
        self.dash_accel = 1.0
        self.left_tap_timer = 0
        self.right_tap_timer = 0
        self.double_tap_limit = 20
        self.dash_timer = 0
        self.dash_duration = 15

        self.is_braking = False
        self.brake_direction = 0
        self.brake_accel = 0.5

        self.is_crouching = False
        self.crouch_friction = 0.35

        self.is_sliding = False
        self.slide_speed = 6.2
        self.slide_timer = 0
        self.slide_duration = 27
        self.slide_friction = 0.8
        self.slide_stand_timer = 0
        self.slide_stand_duration = 38

        self.is_guarding = False
        self.guard_friction = 0.5

        self.jump_speed = -12.64
        self.jump_animation_active = False
        self.jump_timer = 0
        self.jump_duration = 30
        self.jump_limit_timer = 0
        self.jump_limit_duration = 2
        self.jump_limit_friction = 2
        self.land_timer = 0
        self.land_duration = 4

        self.is_hovering = False
        self.hover_count = 0
        self.hover_speed = -5.9
        self.hover_gravity = 0.24
        self.hover_max_fall_speed = 3
        self.hover_max_speed = 3.07
        self.hover_accel = 0.2
        self.hover_fliction = 0.1
        self.is_spitting = False

        self.max_hp = 100
        self.hp = self.max_hp

        self.is_attacking=False
        self.command_timer=0
        self.command_limit=15

        animations.load(self)

    def handle_event(self, event):
        kirby_input.handle_event(self, event)

    def update(self):
        physics.update_timer(self)
        kirby_input.handle_input(self)
        physics.update_velocity(self)
        physics.update_position(self)
        physics.limit_position(self, self.screen_width)
        animations.update(self)

    def draw(self, screen):
        animations.draw(self, screen)
