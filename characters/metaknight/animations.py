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

    # 左向きの場合は左右反転
    if meta.direction == -1:
        image = pygame.transform.flip(image, True, False)

    # 下端中央を基準に表示
    rect = image.get_rect(
        midbottom=(meta.x, meta.y + 57)
    )

    screen.blit(image, rect)