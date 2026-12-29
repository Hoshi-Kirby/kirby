import pygame


class BattleIntro:
    def __init__(self):
        # 共通タイマー
        self.timer = 0
        self.finished = False

        # 演出の時間設定
        self.walk_duration = 60
        self.intro_duration = 95
        self.duration = self.walk_duration + self.intro_duration

        # カービィの位置
        self.kirby_start_x = -40
        self.kirby_end_x = 120
        self.kirby_y = 423

        # メタナイトの位置
        self.meta_x = 600
        self.meta_y = 423

        # カービィの画像
        self.kirby_walk_images = []

        for i in range(1, 11):
            image = pygame.image.load(
                f"assets/images/kirby/walk{i}.png"
            ).convert_alpha()

            image = pygame.transform.scale_by(image, 3)
            self.kirby_walk_images.append(image)

        self.kirby_idle_image = pygame.image.load(
            "assets/images/kirby/idle1.png"
        ).convert_alpha()

        self.kirby_idle_image = pygame.transform.scale_by(
            self.kirby_idle_image, 3
        )

        # メタナイトの登場画像
        self.meta_intro_images = []

        for i in range(1, 18):
            image = pygame.image.load(
                f"assets/images/metaknight/intro{i}.png"
            ).convert_alpha()

            image = pygame.transform.scale_by(image, 3)
            self.meta_intro_images.append(image)

        # カービィの歩きアニメーション
        self.walk_pattern = [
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
        ]

        # メタナイトの登場アニメーション
        self.meta_pattern = [
            (0, 3),
            (1, 3),
            (2, 3),
            (3, 3),
            (4, 3),
            (5, 3),
            (6, 3),
            (7, 3),
            (8, 3),
            (9, 20),
            (10, 3),
            (11, 3),
            (12, 3),
            (13, 3),
            (14, 3),
            (15, 3),
            (16, 30),
        ]

    def get_pattern_image(self, images, pattern, timer, loop=False):
        # ループする場合は周期内の時間に変換
        total = sum(duration for _, duration in pattern)

        if loop:
            timer %= total

        # 経過時間から表示する画像を決定
        elapsed = 0

        for index, duration in pattern:
            elapsed += duration

            if timer < elapsed:
                return images[index]

        # アニメーション終了後は最後の画像
        return images[pattern[-1][0]]

    def get_kirby_x(self):
        # 最初の60フレームで左から歩いてくる
        progress = min(self.timer / self.walk_duration, 1)

        return (
            self.kirby_start_x
            + (self.kirby_end_x - self.kirby_start_x) * progress
        )

    def get_kirby_image(self):
        if self.timer < self.walk_duration:
            return self.get_pattern_image(
                self.kirby_walk_images,
                self.walk_pattern,
                self.timer,
                loop=True
            )

        return self.kirby_idle_image

    def get_meta_image(self):
        # カービィが歩いている間はintro1で待機
        if self.timer < self.walk_duration:
            return self.meta_intro_images[0]

        # メタナイトの演出開始からの時間
        meta_timer = self.timer - self.walk_duration

        return self.get_pattern_image(
            self.meta_intro_images,
            self.meta_pattern,
            meta_timer
        )

    def update(self):
        if self.finished:
            return

        self.timer += 1

        if self.timer >= self.duration:
            self.finished = True

    def draw(self, screen):
        # カービィ
        kirby_image = self.get_kirby_image()

        kirby_rect = kirby_image.get_rect(
            midbottom=(self.get_kirby_x(), self.kirby_y)
        )

        screen.blit(kirby_image, kirby_rect)

        # メタナイト
        meta_image = self.get_meta_image()

        meta_rect = meta_image.get_rect(
            midbottom=(self.meta_x, self.meta_y + 57)
        )

        screen.blit(meta_image, meta_rect)