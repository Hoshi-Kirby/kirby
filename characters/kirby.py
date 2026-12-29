import pygame
from core.animation import Animation

class Kirby:
    def __init__(self):
        # 位置
        self.x = 300.0
        self.y = 423.0
        self.ground_y = 423.0
        self.direction = 1

        # 速度
        self.vx = 0.0
        self.vy = 0.0

        # 加速度
        self.ax = 0.0
        self.gravity = 0.554
        self.ay = 0
        self.land_friction = 0.2
        self.air_friction=0.1

        # 歩き設定
        self.walk_max_speed = 4.0  # 歩き最高速度
        self.walk_accel = 1.0     # 歩き加速度

        # ダッシュ設定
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

        # しゃがみ設定
        self.is_crouching = False
        self.crouch_friction = 0.35

        # スライディング設定
        self.is_sliding = False
        self.slide_speed = 6.2
        self.slide_timer = 0
        self.slide_duration = 27
        self.slide_friction = 0.8
        self.slide_stand_timer = 0
        self.slide_stand_duration = 38

        # ガード設定
        self.is_guarding = False
        self.guard_friction = 0.5

        # ジャンプ設定
        self.jump_speed = -12.64
        self.jump_animation_active = False
        self.jump_timer = 0
        self.jump_duration = 30
        self.jump_limit_timer = 0
        self.jump_limit_duration = 2
        self.jump_limit_friction = 2

        self.land_timer = 0
        self.land_duration = 4

        # ホバリング状態
        self.is_hovering = False
        self.hover_count = 0

        self.hover_speed = -5.9
        self.hover_gravity = 0.24
        self.hover_max_fall_speed = 3

        self.hover_max_speed = 3.07
        self.hover_accel = 0.2
        self.hover_fliction = 0.1

        self.is_spitting = False


        # 画像の読み込み
        idle_images = []
        for i in range(1, 4):
            image = pygame.image.load(
                f"assets/images/kirby/idle{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            idle_images.append(image)

        walk_images = []
        for i in range(1, 11):
            image = pygame.image.load(
                f"assets/images/kirby/walk{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            walk_images.append(image)

        dash_images = []
        for i in range(1, 9):
            image = pygame.image.load(
                f"assets/images/kirby/dash{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            dash_images.append(image)

        self.brake_image = pygame.image.load(
            "assets/images/kirby/brake.png"
        ).convert_alpha()
        self.brake_image = pygame.transform.scale_by(self.brake_image, 3)

        crouch_images = []
        for i in range(1, 4):
            image = pygame.image.load(
                f"assets/images/kirby/crouch{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            crouch_images.append(image)

        slide_images = []
        for i in range(1, 3):
            image = pygame.image.load(
                f"assets/images/kirby/slide{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            slide_images.append(image)
            
        guard_images = []
        for i in range(1, 3):
            image = pygame.image.load(
                f"assets/images/kirby/guard{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            guard_images.append(image)
        
        jump_images = []
        for i in range(1, 8):
            image = pygame.image.load(
                f"assets/images/kirby/jump{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            jump_images.append(image)
        
        fall_images = []
        for i in range(1, 3):
            image = pygame.image.load(
                f"assets/images/kirby/fall{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            fall_images.append(image)
        
        hover_images = []
        for i in range(1, 12):
            image = pygame.image.load(
                f"assets/images/kirby/hover{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            hover_images.append(image)
            
        spit_images = []
        for i in range(1, 6):
            image = pygame.image.load(
                f"assets/images/kirby/spit{i}.png"
            ).convert_alpha()
            image = pygame.transform.scale_by(image, 3)
            spit_images.append(image)
        

        # 待機アニメ
        self.idle_animation = Animation(
            images=idle_images,
            pattern=[
                (0, 62),
                (1, 2),
                (2, 6),
                (1, 4),

                (0, 64),
                (1, 2),
                (2, 4),
                (1, 2),

                (0, 8),
                (1, 2),
                (2, 6),
                (1, 4),

                (0, 120),
            ],
            loop=True
        )
        # 歩くアニメ
        self.walk_animation = Animation(
            images=walk_images,
            pattern=[
                (0, 6),
                (1, 4),
                (2, 3),
                (3, 4),
                (4, 3),
                (5, 6),
                (6, 4),
                (7, 3),
                (8, 4),
                (9, 3),
            ],
            loop=True
        )
        # ダッシュアニメ
        self.dash_animation = Animation(
            images=dash_images,
            pattern=[
                (0, 3),
                (1, 2),
                (2, 2),
                (3, 2),
                (4, 3),
                (5, 2),
                (6, 2),
                (7, 2),
            ],
            loop=True
        )
        # ブレーキアニメ
        self.brake_animation = Animation(
            images=[self.brake_image],
            pattern=[(0, 1)],
            loop=True
        )
        # しゃがみアニメ
        self.crouch_animation = Animation(
            images=crouch_images,
            pattern=[
                (0, 62),
                (1, 2),
                (2, 6),
                (1, 4),

                (0, 64),
                (1, 2),
                (2, 4),
                (1, 2),

                (0, 8),
                (1, 2),
                (2, 6),
                (1, 4),

                (0, 120),
            ],
            loop=True
        )
        # スライディングアニメ
        self.slide_animation = Animation(
            images=slide_images,
            pattern=[
                (0, 35),
                (1, 3),
            ],
            loop=False
        )
        # ガードアニメ
        self.guard_animation = Animation(
            images=guard_images,
            pattern=[
                (0, 2),
                (1, 2),
            ],
            loop=True
        )
        # ジャンプアニメ
        self.jump_animation = Animation(
            images=jump_images,
            pattern=[
                (0, 20),
                (1, 2),
                (2, 2),
                (3, 2),
                (4, 2),
                (5, 2),
                (6, 2),
            ],
            loop=False
        )
        
        # 落下アニメ
        self.fall_animation = Animation(
            images=fall_images,
            pattern=[
                (0, 3),
                (1, 3),
            ],
            loop=True
        )

        # ホバリングアニメ1
        self.hover_first_animation = Animation(
            images=hover_images,
            pattern=[
                (0, 3),
                (1, 2),
                (2, 3),
                (3, 2),
                (4, 3),
                (9, 2),
                (5, 3),
                (6, 2),
                (7, 3),
                (8, 2),
                (5, 3),
            ],
            loop=False
        )
        # ホバリングアニメ2
        self.hover_repeat_animation = Animation(
            images=hover_images,
            pattern=[
                (9, 2),
                (5, 3),
                (6, 2),
                (7, 3),
                (8, 2),
                (5, 3),
            ],
            loop=False
        )
        # ホバーアニメ
        self.hover_idle_animation = Animation(
            images=hover_images,
            pattern=[
                (9, 3),
                (10, 3),
            ],
            loop=True
        )
        
        # 空気弾アニメ
        self.spit_animation = Animation(
            images=spit_images,
            pattern=[
                (0, 3),
                (1, 3),
                (2, 3),
                (3, 3),
                (4, 3),
            ],
            loop=False
        )

        self.animation = self.idle_animation

    def handle_event(self, event):
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                self.right_tap_timer = self.double_tap_limit
            if event.key == pygame.K_a:
                self.left_tap_timer = self.double_tap_limit

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                # 左ダッシュ中に右入力 → ブレーキ
                if self.vx < -self.walk_max_speed and self.y == self.ground_y:
                    self.is_braking = True
                    self.is_dashing = False
                    self.dash_timer = 0
                # ダブルタップ判定
                if self.right_tap_timer > 0 and self.y == self.ground_y:
                    self.dash_timer = self.dash_duration
                self.right_tap_timer = 0

            elif event.key == pygame.K_a:
                # 右ダッシュ中に左入力 → ブレーキ
                if self.vx > self.walk_max_speed and self.y == self.ground_y:
                    self.is_braking = True
                    self.is_dashing = False
                    self.dash_timer = 0
                # ダブルタップ判定
                if self.left_tap_timer > 0 and self.y == self.ground_y:
                    self.dash_timer = self.dash_duration
                self.left_tap_timer = 0
            
            if event.key == pygame.K_s:
                if self.vx!=0 and not self.is_spitting:
                    self.direction = self.vx/abs(self.vx)
            
            if event.key == pygame.K_w:
                if self.is_hovering:
                        self.is_hovering = True
                        self.vy=self.hover_speed
                        self.hover_count += 1
                        self.hover_first_animation.reset()
                        self.hover_repeat_animation.reset()

            if event.key == pygame.K_SPACE:
                if not self.is_sliding:
                    #スライディング
                    if self.is_crouching:
                        self.is_sliding = True
                        self.slide_timer = self.slide_duration
                        self.slide_stand_timer = self.slide_stand_duration
                    #空中
                    elif self.y < self.ground_y or self.is_hovering:
                        self.is_hovering = True
                        self.is_dashing = False
                        self.vy=self.hover_speed
                        self.hover_count += 1
                        self.hover_first_animation.reset()
                        self.hover_repeat_animation.reset()
                    #地上
                    elif not self.is_guarding and not self.is_spitting:
                        self.vy=self.jump_speed
                        self.jump_animation_active=True
                        self.jump_timer = self.jump_duration
                        self.jump_animation.reset()

    def handle_input(self):
        keys = pygame.key.get_pressed()

        #加速摩擦
        if self.is_dashing and self.y == self.ground_y:
            max_speed = self.dash_max_speed
            accel = self.dash_accel
        elif self.is_hovering or self.is_spitting:
            max_speed = self.hover_max_speed
            accel = self.hover_accel
        else:
            max_speed = self.walk_max_speed
            accel = self.walk_accel

        #キーが押されたとき
        if keys[pygame.K_d] and not keys[pygame.K_a]:
            target = max_speed
            if not self.is_braking and not self.is_sliding and not self.is_guarding:
                self.direction=1
            #着地時
            if self.y >= self.ground_y and self.vy > 0:
                if self.is_dashing:
                    self.dash_timer = self.dash_duration
        elif keys[pygame.K_a] and not keys[pygame.K_d]:
            target = -max_speed
            if not self.is_braking and not self.is_sliding and not self.is_guarding:
                self.direction=-1
            #着地時
            if self.y >= self.ground_y and self.vy > 0:
                if self.is_dashing:
                    self.dash_timer = self.dash_duration
        else:
            target = 0

        if keys[pygame.K_s]:
            if not self.is_sliding and not self.is_guarding and not self.is_spitting:
                self.is_crouching = True
                self.is_dashing = False
                target = 0
        else:
            self.is_crouching = False

        if keys[pygame.K_w]:
            if self.is_hovering and (self.hover_first_animation.finished or self.hover_repeat_animation.finished):
                self.is_hovering = True
                self.vy=self.hover_speed
                self.hover_count += 1
                self.hover_first_animation.reset()
                self.hover_repeat_animation.reset()

        if keys[pygame.K_SPACE]:
            if self.is_hovering and (self.hover_first_animation.finished or self.hover_repeat_animation.finished):
                self.is_hovering = True
                self.vy=self.hover_speed
                self.hover_count += 1
                self.hover_first_animation.reset()
                self.hover_repeat_animation.reset()
        

        if keys[pygame.K_LSHIFT]:
            if not self.is_sliding and not self.is_spitting:
                self.is_guarding = True
                self.is_dashing = False
                target = 0
        else:
            self.is_guarding = False

        if self.is_braking:
            target = 0

        # ダッシュとブレーキの処理
        if abs(self.vx)<=self.walk_max_speed and self.y == self.ground_y:
            self.is_dashing = False
        if self.dash_timer>0:
            if self.vx != 0:
                self.is_dashing = True
                self.is_braking = False

        if self.is_braking:
            if self.direction * self.vx <= 0:
                self.is_braking = False

        # 減速摩擦
        if target == 0 or (self.vx*target>0 and abs(self.vx) > abs(target)):
            if  self.y == self.ground_y:
                accel = self.land_friction
            elif self.is_hovering or self.is_spitting:
                accel = self.hover_fliction
            else:
                if self.jump_limit_timer>0:
                    accel = self.jump_limit_friction
                else:
                    accel = self.air_friction

        if self.is_guarding:
            accel = self.guard_friction
        elif self.is_braking:
            accel = self.brake_accel
        elif self.is_crouching:
            accel = self.crouch_friction

        #速度処理

        if self.vx < target:
            self.ax = min(accel, target - self.vx)
        elif self.vx > target:
            self.ax = -min(accel, self.vx - target)
        else:
            self.ax = 0

        if self.is_sliding:
            if self.slide_timer>0:
                self.vx = self.slide_speed*self.direction
                self.ax = 0
            elif self.slide_stand_timer>0:
                accel=self.slide_friction
                if self.vx < 0:
                    self.ax = min(accel,- self.vx)
                elif self.vx > 0:
                    self.ax = -min(accel, self.vx)
                else:
                    self.ax = 0

    def update_velocity(self):
        if self.y >= self.ground_y and self.vy > 0:
            self.land_timer = self.land_duration
            if self.is_hovering:
                self.is_hovering=False
                self.hover_count = 0
                self.is_spitting=True

        if self.is_hovering:
            self.ay = self.hover_gravity
        else:
            self.ay = self.gravity
            
        self.vx += self.ax
        self.vy += self.ay
        
        if self.is_hovering:
            if self.vy > self.hover_max_fall_speed:
                self.vy = self.hover_max_fall_speed
        else:
            if self.vy > -self.jump_speed:
                self.vy = -self.jump_speed
        if self.y >= self.ground_y and self.vy > 0:
            self.vy=0
            self.y= self.ground_y
    def update_position(self):
        self.x += self.vx
        self.y += self.vy
    def update_timer(self):
        if self.left_tap_timer > 0:
            self.left_tap_timer -= 1
        if self.right_tap_timer > 0:
            self.right_tap_timer -= 1

        if self.dash_timer > 0:
            self.dash_timer -= 1

        if self.slide_timer > 0:
            self.slide_timer -= 1
        if self.slide_stand_timer > 0:
            self.slide_stand_timer -= 1
        else:
            self.is_sliding=False

        if self.jump_timer > 0:
            self.jump_timer -= 1
            if self.jump_timer == 0:
                self.jump_limit_timer = self.jump_limit_duration
        if self.jump_limit_timer > 0:
                    self.jump_limit_timer -= 1
        if self.land_timer > 0:
            self.land_timer -= 1
    def update_animation(self):
        if self.is_dashing or abs(self.vx) > self.walk_max_speed:
            new_animation = self.dash_animation
        elif abs(self.vx) > 0:
            new_animation = self.walk_animation
        else:
            new_animation = self.idle_animation

        if self.is_sliding:
            new_animation = self.slide_animation
        elif self.is_spitting:
            if self.spit_animation.finished:
                self.spit_animation.reset()
                self.is_spitting=False
            else:
                new_animation = self.spit_animation
        elif self.is_guarding:
            new_animation = self.guard_animation
        elif self.is_braking:
           new_animation = self.brake_animation
        elif self.is_crouching:
            new_animation = self.crouch_animation
        elif self.land_timer > 0 and not self.is_dashing:
            new_animation = self.crouch_animation
            

        # 空中
        if self.y < self.ground_y or self.is_hovering:
            if self.is_hovering:
                if self.hover_first_animation.finished or self.hover_repeat_animation.finished:
                    new_animation = self.hover_idle_animation
                else:
                    if self.hover_count == 1:
                        new_animation = self.hover_first_animation
                    else:
                        new_animation = self.hover_repeat_animation

            else:
                if self.jump_animation.finished:
                    self.jump_animation_active=False
                if self.jump_animation_active:
                    new_animation = self.jump_animation
                else:
                    new_animation = self.fall_animation

        if self.animation != new_animation:
            new_animation.reset()
            self.animation = new_animation

        self.animation.update()

    def update(self):
        self.update_timer()
        self.handle_input()
        self.update_velocity()
        self.update_position()
        self.update_animation()

    def draw(self, screen):
        image = self.animation.get_image()

        if self.direction == -1:
            image = pygame.transform.flip(image, True, False)

        rect = image.get_rect(midbottom=(self.x, self.y))
        screen.blit(image, rect)