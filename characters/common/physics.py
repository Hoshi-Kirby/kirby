def update_velocity(character):
    if character.y >= character.ground_y and character.vy > 0:
        character.land_timer = character.land_duration
        character.a_d_animation.finished = True
        if character.is_hovering:
            character.is_hovering = False
            character.hover_count = 0
            character.is_spitting = True
            character.spit_animation.reset()

    if character.is_hovering:
        character.ay = character.hover_gravity
    else:
        character.ay = character.gravity

    character.vx += character.ax
    character.vy += character.ay

    if character.is_hovering:
        if character.vy > character.hover_max_fall_speed:
            character.vy = character.hover_max_fall_speed
    else:
        if character.vy > -character.jump_speed:
            character.vy = -character.jump_speed
    if character.y >= character.ground_y and character.vy > 0:
        character.vy = 0
        character.y = character.ground_y


def update_position(character):
    character.x += character.vx
    character.y += character.vy

def limit_position(character, screen_width):
    # 左端
    if character.x < 36:
        character.x = 36
    # 右端
    elif character.x > screen_width - 36:
        character.x = screen_width - 36
    # 上端
    if character.y < 72:
        character.y = 72

def update_timer(character):
    if character.left_tap_timer > 0:
        character.left_tap_timer -= 1
    if character.right_tap_timer > 0:
        character.right_tap_timer -= 1
    if character.dash_timer > 0:
        character.dash_timer -= 1
    if character.slide_timer > 0:
        character.slide_timer -= 1
    if character.slide_stand_timer > 0:
        character.slide_stand_timer -= 1
    else:
        character.is_sliding = False
    if character.jump_timer > 0:
        character.jump_timer -= 1
        if character.jump_timer == 0:
            character.jump_limit_timer = character.jump_limit_duration
    if character.jump_limit_timer > 0:
        character.jump_limit_timer -= 1
    if character.land_timer > 0:
        character.land_timer -= 1

    if character.command_timer > 0:
        character.command_timer -= 1
