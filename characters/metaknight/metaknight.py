from characters.metaknight import animations


class MetaKnight:
    def __init__(self):
        # 位置
        self.x = 600.0
        self.y = 423.0
        self.direction = -1

        # 速度
        self.vx = 0.0
        self.vy = 0.0

        # 加速度
        self.ax = 0.0
        self.ay = 0.0

        # HP
        self.max_hp = 100
        self.hp = self.max_hp

        # アニメーション読み込み
        animations.load(self)

    def update(self):
        animations.update(self)

    def draw(self, screen):
        animations.draw(self, screen)