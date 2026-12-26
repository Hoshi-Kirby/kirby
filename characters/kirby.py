import pygame
from core.animation import Animation

class Kirby:
    def __init__(self):
        # 位置
        self.x = 300.0
        self.y = 423.0
        self.direction = 1

        # 速度
        self.vx = 0.0
        self.vy = 0.0

        # 加速度
        self.ax = 0.0
        self.ay = 0.0

        # 歩き設定
        self.walk_max_speed = 4.0  # 歩き最高速度
        self.walk_accel = 1.0     # 歩き加速度
        self.walk_friction = 0.2   # キーを離したときの減速度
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
                if self.vx<0 and self.is_dashing:
                    self.is_braking = True
                    self.is_dashing = False
                    self.dash_timer = 0
                # ダブルタップ判定
                if self.right_tap_timer > 0:
                    self.dash_timer = self.dash_duration
                    self.dash_direction = 1
                self.right_tap_timer = 0

            elif event.key == pygame.K_a:
                # 右ダッシュ中に左入力 → ブレーキ
                if self.vx>0 and self.is_dashing:
                    self.is_braking = True
                    self.is_dashing = False
                    self.dash_timer = 0
                # ダブルタップ判定
                if self.left_tap_timer > 0:
                    self.dash_timer = self.dash_duration
                    self.dash_direction = -1
                self.left_tap_timer = 0
            
            if event.key == pygame.K_s:
                if self.vx!=0:
                    self.direction = self.vx/abs(self.vx)

            if event.key == pygame.K_SPACE:
                if self.is_crouching and not self.is_sliding:
                    self.is_sliding = True
                    self.slide_timer = self.slide_duration
                    self.slide_stand_timer = self.slide_stand_duration

    def handle_input(self):
        keys = pygame.key.get_pressed()

        if self.is_dashing:
            max_speed = self.dash_max_speed
            accel = self.dash_accel
        else:
            max_speed = self.walk_max_speed
            accel = self.walk_accel
        
        if keys[pygame.K_d] and not keys[pygame.K_a]:
            target = max_speed
            if not self.is_braking and not self.is_sliding:
                self.direction=1
        elif keys[pygame.K_a] and not keys[pygame.K_d]:
            target = -max_speed
            if not self.is_braking and not self.is_sliding:
                self.direction=-1
        else:
            target = 0

        if keys[pygame.K_s]:
            if not self.is_sliding:
                self.is_crouching = True
                self.is_dashing = False
                target = 0
        else:
            self.is_crouching = False

        if self.is_braking:
            target = 0

        # ダッシュとブレーキの処理
        if abs(self.vx)<=self.walk_max_speed:
            self.is_dashing = False
        if self.dash_timer>0:
            self.is_dashing = True
            self.is_braking = False

        if self.is_braking:
            if self.direction * self.vx <= 0:
                self.is_braking = False

        # 速度処理
        if target == 0:
            accel = self.walk_friction

        if self.is_braking:
            accel = self.brake_accel
        elif self.is_crouching:
            accel = self.crouch_friction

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
        self.vx += self.ax
        self.vy += self.ay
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
    def update_animation(self):
        speed = abs(self.vx)

        if self.is_dashing:
            new_animation = self.dash_animation
        elif speed > 0:
            new_animation = self.walk_animation
        else:
            new_animation = self.idle_animation

        if self.is_sliding:
            new_animation = self.slide_animation
        elif self.is_braking:
           new_animation = self.brake_animation
        elif self.is_crouching:
            new_animation = self.crouch_animation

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