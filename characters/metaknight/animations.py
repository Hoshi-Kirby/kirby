import pygame
from core.animation import Animation


def load(meta):
    # 待機画像を読み込む
    image = pygame.image.load(
        "assets/images/metaknight/idle.png"
    ).convert_alpha()

    # 3倍に拡大
    image = pygame.transform.scale_by(image, 3)

    # 待機アニメーション
    meta.idle_animation = Animation(
        images=[image],
        pattern=[(0, 1)],
        loop=True
    )

    meta.animation = meta.idle_animation


def update(meta):
    meta.animation.update()


def draw(meta, screen):
    image = meta.animation.get_image()
    offset_x, offset_y = meta.animation.offset

    if meta.direction == -1:
        image = pygame.transform.flip(image, True, False)
        offset_x = -offset_x

    rect = image.get_rect(
        midbottom=(
            meta.x + offset_x,
            meta.y + offset_y
        )
    )

    screen.blit(image, rect)