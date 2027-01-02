import pygame
from characters.common.movement import calculate_acceleration
from characters.kirby import actions


def handle_event(kirby, event):
    keys = pygame.key.get_pressed()
    if event.type == pygame.KEYUP:
        if event.key == pygame.K_d:
            kirby.right_tap_timer = kirby.double_tap_limit
        if event.key == pygame.K_a:
            kirby.left_tap_timer = kirby.double_tap_limit
    elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_d:
            if kirby.right_tap_timer > 0 and kirby.y == kirby.ground_y:
                kirby.dash_timer = kirby.dash_duration
            kirby.right_tap_timer = 0

        elif event.key == pygame.K_a:
            if kirby.left_tap_timer > 0 and kirby.y == kirby.ground_y:
                kirby.dash_timer = kirby.dash_duration
            kirby.left_tap_timer = 0

        elif event.key == pygame.K_s:
            if not keys[pygame.K_a] and not keys[pygame.K_d]:
                kirby.command_timer = kirby.command_limit

        if not kirby.is_attacking:
            if event.key == pygame.K_d:
                if kirby.vx < -kirby.walk_max_speed and kirby.y == kirby.ground_y:
                    kirby.is_braking = True
                    kirby.is_dashing = False
                    kirby.dash_timer = 0

            elif event.key == pygame.K_a:
                if kirby.vx > kirby.walk_max_speed and kirby.y == kirby.ground_y:
                    kirby.is_braking = True
                    kirby.is_dashing = False
                    kirby.dash_timer = 0

            if event.key == pygame.K_s:
                if kirby.vx != 0 and not kirby.is_spitting:
                    kirby.direction = kirby.vx / abs(kirby.vx)

            if event.key == pygame.K_w:
                if kirby.is_hovering:
                    actions.start_hover(kirby)

            if event.key == pygame.K_SPACE:
                if not kirby.is_sliding:
                    if kirby.is_crouching:
                        actions.start_slide(kirby)
                    elif kirby.y < kirby.ground_y or kirby.is_hovering:
                        kirby.is_dashing = False
                        actions.start_hover(kirby)
                    elif not kirby.is_guarding and not kirby.is_spitting:
                        actions.start_jump(kirby)

    if event.type == pygame.MOUSEBUTTONDOWN:
        if not kirby.is_attacking:
            kirby.is_attacking = True
            if event.button == 1:
                if kirby.y == kirby.ground_y:
                    if kirby.command_timer>0 and (keys[pygame.K_d] or keys[pygame.K_a]):
                        kirby.g_df_animation.reset()
                        kirby.vx = 6 * kirby.direction
                    elif kirby.is_dashing:
                        kirby.g_d_n_animation.reset()
                        kirby.vx = 8 * kirby.direction
                    else:
                        if keys[pygame.K_w]:
                            kirby.g_u_animation.reset()
                        else:
                            kirby.g_n_animation.reset()
                elif kirby.is_hovering:
                    kirby.is_hovering = False
                    kirby.hover_count = 0
                    kirby.is_spitting = True
                    kirby.spit_animation.reset()
                else:
                    kirby.jump_timer = 0
                    if kirby.is_dashing:
                        kirby.a_d_n_animation.reset()
                    else:
                        if keys[pygame.K_s]:
                            kirby.a_d_animation.reset()
                            kirby.vx = 10 * kirby.direction
                            kirby.vy = 10
                        else:
                            kirby.a_n_animation.reset()
            if event.button == 3:
                if kirby.y == kirby.ground_y:
                    if kirby.is_dashing:
                        pass
                    else:
                        pass
                elif not kirby.is_hovering:
                    kirby.jump_timer = 0
                    if kirby.is_dashing:
                        kirby.a_d_n_r_animation.reset()
                        kirby.vx = 9 * kirby.direction
                        kirby.vy = -4
                        




def handle_input(kirby):
    keys = pygame.key.get_pressed()

    if kirby.is_dashing and kirby.y == kirby.ground_y:
        max_speed = kirby.dash_max_speed
        accel = kirby.dash_accel
    elif kirby.is_hovering or kirby.is_spitting:
        max_speed = kirby.hover_max_speed
        accel = kirby.hover_accel
    else:
        max_speed = kirby.walk_max_speed
        accel = kirby.walk_accel

    if keys[pygame.K_d] and not keys[pygame.K_a] and not kirby.is_attacking:
        target = max_speed
        if not kirby.is_braking and not kirby.is_sliding and not kirby.is_guarding:
            kirby.direction = 1
        if kirby.y >= kirby.ground_y and kirby.vy > 0:
            if kirby.is_dashing:
                kirby.dash_timer = kirby.dash_duration
    elif keys[pygame.K_a] and not keys[pygame.K_d] and not kirby.is_attacking:
        target = -max_speed
        if not kirby.is_braking and not kirby.is_sliding and not kirby.is_guarding:
            kirby.direction = -1
        if kirby.y >= kirby.ground_y and kirby.vy > 0:
            if kirby.is_dashing:
                kirby.dash_timer = kirby.dash_duration
    else:
        target = 0

    if keys[pygame.K_s]:
        if not kirby.is_sliding and not kirby.is_guarding and not kirby.is_spitting and not kirby.is_attacking:
            kirby.is_crouching = True
            kirby.is_dashing = False
            target = 0
    else:
        kirby.is_crouching = False

    if keys[pygame.K_w]:
        if kirby.is_hovering and (kirby.hover_first_animation.finished or kirby.hover_repeat_animation.finished):
            actions.start_hover(kirby)

    if keys[pygame.K_SPACE]:
        if kirby.is_hovering and (kirby.hover_first_animation.finished or kirby.hover_repeat_animation.finished):
            actions.start_hover(kirby)

    if keys[pygame.K_LSHIFT]:
        if not kirby.is_sliding and not kirby.is_spitting:
            kirby.is_guarding = True
            kirby.is_dashing = False
            target = 0
    else:
        kirby.is_guarding = False

    if kirby.is_braking:
        target = 0

    if abs(kirby.vx) <= kirby.walk_max_speed and kirby.y == kirby.ground_y:
        kirby.is_dashing = False
    if kirby.dash_timer > 0:
        if kirby.vx != 0:
            kirby.is_dashing = True
            kirby.is_braking = False

    if kirby.is_braking:
        if kirby.direction * kirby.vx <= 0:
            kirby.is_braking = False

    if target == 0 or (kirby.vx * target > 0 and abs(kirby.vx) > abs(target)):
        if kirby.y == kirby.ground_y:
            accel = kirby.land_friction
        elif kirby.is_hovering or kirby.is_spitting:
            accel = kirby.hover_fliction
        else:
            if kirby.jump_limit_timer > 0:
                accel = kirby.jump_limit_friction
            else:
                accel = kirby.air_friction

    if kirby.is_guarding:
        accel = kirby.guard_friction
    elif kirby.is_braking:
        accel = kirby.brake_accel
    elif kirby.is_crouching:
        accel = kirby.crouch_friction

    kirby.ax = calculate_acceleration(kirby.vx, target, accel)

    if kirby.is_sliding:
        if kirby.slide_timer > 0:
            kirby.vx = kirby.slide_speed * kirby.direction
            kirby.ax = 0
        elif kirby.slide_stand_timer > 0:
            kirby.ax = calculate_acceleration(kirby.vx, 0, kirby.slide_friction)
