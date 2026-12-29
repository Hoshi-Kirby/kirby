def start_hover(kirby):
    kirby.is_hovering = True
    kirby.vy = kirby.hover_speed
    kirby.hover_count += 1
    kirby.hover_first_animation.reset()
    kirby.hover_repeat_animation.reset()


def start_slide(kirby):
    kirby.is_sliding = True
    kirby.slide_timer = kirby.slide_duration
    kirby.slide_stand_timer = kirby.slide_stand_duration


def start_jump(kirby):
    kirby.vy = kirby.jump_speed
    kirby.jump_animation_active = True
    kirby.jump_timer = kirby.jump_duration
    kirby.jump_animation.reset()
