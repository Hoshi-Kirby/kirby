import pygame
from core.animation import Animation


def load(kirby):
    def load_frames(prefix, count):
        frames = []
        for i in range(1, count + 1):
            image = pygame.image.load(f"assets/images/kirby/{prefix}{i}.png").convert_alpha()
            frames.append(pygame.transform.scale_by(image, 3))
        return frames

    idle_images = load_frames('idle', 3)
    walk_images = load_frames('walk', 10)
    dash_images = load_frames('dash', 8)
    kirby.brake_image = pygame.image.load('assets/images/kirby/brake.png').convert_alpha()
    kirby.brake_image = pygame.transform.scale_by(kirby.brake_image, 3)
    crouch_images = load_frames('crouch', 3)
    slide_images = load_frames('slide', 2)
    guard_images = load_frames('guard', 2)
    jump_images = load_frames('jump', 7)
    fall_images = load_frames('fall', 2)
    hover_images = load_frames('hover', 11)
    spit_images = load_frames('spit', 5)
    #攻撃
    g_n_images = load_frames("g_n", 6)
    g_u_images = load_frames("g_u", 4)
    g_d_n_images = load_frames("g_d_n", 3)
    a_n_images = load_frames("a_n", 5)
    a_d_images = load_frames("a_d", 1)
    a_d_n_images = load_frames("a_d_n", 8)
    g_df_images = load_frames("g_df", 4)

    a_d_n_r_images = load_frames("a_d_n_r", 3)

    blink_pattern = [
        (0, 62), (1, 2), (2, 6), (1, 4),
        (0, 64), (1, 2), (2, 4), (1, 2),
        (0, 8), (1, 2), (2, 6), (1, 4), (0, 120),
    ]
    kirby.idle_animation = Animation(idle_images, blink_pattern, loop=True)
    kirby.walk_animation = Animation(walk_images, [
        (0, 6), (1, 4), (2, 3), (3, 4), (4, 3),
        (5, 6), (6, 4), (7, 3), (8, 4), (9, 3),
    ], loop=True)
    kirby.dash_animation = Animation(dash_images, [
        (0, 3), (1, 2), (2, 2), (3, 2),
        (4, 3), (5, 2), (6, 2), (7, 2),
    ], loop=True)
    kirby.brake_animation = Animation([kirby.brake_image], [(0, 1)], loop=True)
    kirby.crouch_animation = Animation(crouch_images, blink_pattern, loop=True)
    kirby.slide_animation = Animation(slide_images, [(0, 35), (1, 3)], loop=False)
    kirby.guard_animation = Animation(guard_images, [(0, 2), (1, 2)], loop=True)
    kirby.jump_animation = Animation(jump_images, [
        (0, 20), (1, 2), (2, 2), (3, 2),
        (4, 2), (5, 2), (6, 2),
    ], loop=False)
    kirby.fall_animation = Animation(fall_images, [(0, 3), (1, 3)], loop=True)
    kirby.hover_first_animation = Animation(hover_images, [
        (0, 3), (1, 2), (2, 3), (3, 2), (4, 3),
        (9, 2), (5, 3), (6, 2), (7, 3), (8, 2), (5, 3),
    ], loop=False)
    kirby.hover_repeat_animation = Animation(hover_images, [
        (9, 2), (5, 3), (6, 2), (7, 3), (8, 2), (5, 3),
    ], loop=False)
    kirby.hover_idle_animation = Animation(hover_images, [(9, 3), (10, 3)], loop=True)
    kirby.spit_animation = Animation(spit_images, [
        (0, 3), (1, 3), (2, 3), (3, 3), (4, 3),
    ], loop=False)
    kirby.animation = kirby.idle_animation
    #攻撃
    kirby.g_n_animation = Animation(
        images=g_n_images,
        pattern=[
            (0, 6),(1, 3),(2, 2),(3, 2),(4, 3),(5, 5),
        ],
        loop=False
    )
    kirby.g_u_animation = Animation(
        images=g_u_images,
        pattern=[
            (0, 6),(1, 5),(2, 5),(3, 6)
        ],
        loop=False
    )
    kirby.g_d_n_animation = Animation(
        images=g_d_n_images,
        pattern=[
            (0, 3),(1, 3),(2, 26)
        ],
        loop=False
    )
    kirby.a_n_animation = Animation(
        images=a_n_images,
        pattern=[
            (0, 4),(1, 3),(2, 3),(3, 3),(4, 6)
        ],
        loop=False
    )
    kirby.a_d_animation = Animation(
        images=a_d_images,
        pattern=[
            (0, 60)
        ],
        loop=False
    )
    kirby.a_d_n_animation = Animation(
            images=a_d_n_images,
            pattern=[
                (0, 3),(1, 3),(2, 3),(3, 3),(4, 3),(5, 3),(6, 3),(7, 3)
            ],
            loop=False,
            offset=(0,48)
        )
    kirby.g_df_animation = Animation(
        images=g_df_images,
        pattern=[
            (0, 4),(1, 4),(2, 4),(3, 20)
        ],
        loop=False
    )
    
    kirby.a_d_n_r_animation = Animation(
        images=a_d_n_r_images,
        pattern=[
            (0, 4),(1, 3),(2, 3),
            (0, 4),(1, 3),(2, 3),
            (0, 4),(1, 3),(2, 3),
            (0, 4),(1, 3),(2, 3),
            (0, 4),(1, 3),(2, 3)
        ],
        loop=False
    )


def update(kirby):
    if kirby.is_dashing or abs(kirby.vx) > kirby.walk_max_speed:
        new_animation = kirby.dash_animation
    elif abs(kirby.vx) > 0:
        new_animation = kirby.walk_animation
    else:
        new_animation = kirby.idle_animation

    if kirby.is_sliding:
        new_animation = kirby.slide_animation
    elif kirby.is_spitting:
        if kirby.spit_animation.finished:
            kirby.is_spitting = False
        else:
            new_animation = kirby.spit_animation
    elif kirby.is_guarding:
        new_animation = kirby.guard_animation
    elif kirby.is_braking:
        new_animation = kirby.brake_animation
    elif kirby.is_crouching:
        new_animation = kirby.crouch_animation
    elif kirby.land_timer > 0 and not kirby.is_dashing:
        new_animation = kirby.crouch_animation

    if (kirby.y < kirby.ground_y or kirby.is_hovering) and not kirby.is_spitting:
        if kirby.is_hovering:
            if kirby.hover_first_animation.finished or kirby.hover_repeat_animation.finished:
                new_animation = kirby.hover_idle_animation
            else:
                if kirby.hover_count == 1:
                    new_animation = kirby.hover_first_animation
                else:
                    new_animation = kirby.hover_repeat_animation
        else:
            if kirby.jump_animation.finished:
                kirby.jump_animation_active = False
            if kirby.jump_animation_active:
                new_animation = kirby.jump_animation
            else:
                new_animation = kirby.fall_animation

    if kirby.is_attacking:
        if not kirby.g_n_animation.finished:
            new_animation = kirby.g_n_animation
        
        elif not kirby.g_u_animation.finished:
            new_animation = kirby.g_u_animation

        elif not kirby.g_d_n_animation.finished:
            new_animation = kirby.g_d_n_animation

        elif not kirby.a_n_animation.finished:
            new_animation = kirby.a_n_animation

        elif not kirby.a_d_animation.finished:
            new_animation = kirby.a_d_animation

        elif not kirby.a_d_n_animation.finished:
            new_animation = kirby.a_d_n_animation

        elif not kirby.g_df_animation.finished:
            new_animation = kirby.g_df_animation
        
        elif not kirby.a_d_n_r_animation.finished:
            new_animation = kirby.a_d_n_r_animation

        else:
            kirby.is_attacking = False

    if kirby.animation != new_animation:
        new_animation.reset()
        kirby.animation = new_animation
    kirby.animation.update()


def draw(kirby, screen):
    image = kirby.animation.get_image()
    offset_x, offset_y = kirby.animation.offset

    if kirby.direction == -1:
        image = pygame.transform.flip(image, True, False)
        offset_x = -offset_x

    rect = image.get_rect(
        midbottom=(
            kirby.x + offset_x,
            kirby.y + offset_y
        )
    )

    screen.blit(image, rect)