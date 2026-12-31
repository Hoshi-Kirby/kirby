import pygame,math
from scenes.battle_intro import BattleIntro
from characters.kirby.kirby import Kirby
from characters.metaknight.metaknight import MetaKnight

class BattleScene:
    def __init__(self, engine):
        self.engine = engine

        self.bg = pygame.image.load("assets/images/bg.png").convert_alpha()
        self.bg = pygame.transform.scale_by(self.bg, 3)
        self.bg_y = 0
        self.bg_time = 0

        self.ground = pygame.image.load("assets/images/ground.png").convert_alpha()
        self.ground = pygame.transform.scale_by(self.ground, 3)

        self.anim_frames = [
            pygame.transform.scale_by(
                pygame.image.load(f"assets/images/anim{i}.png").convert_alpha(), 3
            )
            for i in range(1, 5)
        ]
        
        self.anim_index = 0
        self.anim_timer = 0

        self.fade_alpha = 255
        self.fade_surface = engine.screen.copy()
        self.fade_surface.fill((225,225,225))

        screen_width = engine.screen.get_width()

        self.intro = BattleIntro()
        self.kirby = Kirby(screen_width)
        self.metaknight = MetaKnight()

        
        self.battle_state = "intro"

        # メタナイトのHPバー
        self.hp_bar = pygame.image.load(
            "assets/images/hp_bar.png"
        ).convert_alpha()
        self.hp_bar_fill = pygame.image.load(
            "assets/images/hp_bar_fill.png"
        ).convert_alpha()
        self.hp_bar = pygame.transform.scale_by(self.hp_bar, 3)
        self.hp_bar_fill = pygame.transform.scale_by(self.hp_bar_fill, 3)

        self.hp_bar_x = 490
        self.hp_bar_y = 510

        self.hp_fill_offset_x = 2 * 3
        self.hp_fill_offset_y = 9 * 3

        self.display_hp = 0

        self.hp_bar_duration = 69

        self.hp_fill_speed = self.metaknight.max_hp / self.hp_bar_duration

        # カービィのHPバー
        self.kirby_text = pygame.image.load(
            "assets/images/kirby.png"
        ).convert_alpha()
        self.my_hp_bar = pygame.image.load(
            "assets/images/my_hp_bar.png"
        ).convert_alpha()
        self.my_hp_bar_fill = pygame.image.load(
            "assets/images/my_hp_bar_fill.png"
        ).convert_alpha()
        self.kirby_text = pygame.transform.scale_by(self.kirby_text, 3)
        self.my_hp_bar = pygame.transform.scale_by(self.my_hp_bar, 3)
        self.my_hp_bar_fill = pygame.transform.scale_by(self.my_hp_bar_fill, 3)

        self.my_hp_bar_x = 10
        self.my_hp_bar_y = 525

        self.my_hp_fill_offset_x = 3 * 3
        self.my_hp_fill_offset_y = 3 * 3


    def handle_event(self, event):
        if self.battle_state == "battle":
            self.kirby.handle_event(event)

    def draw_hp_bar(self, screen):
        ratio = self.display_hp / self.metaknight.max_hp
        width = int(self.hp_bar_fill.get_width() * ratio)
        screen.blit(
            self.hp_bar,
            (self.hp_bar_x, self.hp_bar_y)
        )
        if width > 0:
            screen.blit(
                self.hp_bar_fill,
                (
                    self.hp_bar_x + self.hp_fill_offset_x,
                    self.hp_bar_y + self.hp_fill_offset_y
                ),
                (
                    0,
                    0,
                    width,
                    self.hp_bar_fill.get_height()
                )
            )

    def draw_my_hp_bar(self, screen):
        ratio = self.kirby.hp / self.kirby.max_hp

        width = int(self.my_hp_bar_fill.get_width() * ratio)
        screen.blit(
            self.kirby_text,
            (self.my_hp_bar_x, self.my_hp_bar_y-36)
        )
        screen.blit(
            self.my_hp_bar,
            (self.my_hp_bar_x, self.my_hp_bar_y)
        )
        if width > 0:
            screen.blit(
                self.my_hp_bar_fill,
                (
                    self.my_hp_bar_x + self.my_hp_fill_offset_x,
                    self.my_hp_bar_y + self.my_hp_fill_offset_y
                ),
                (
                    0,
                    0,
                    width,
                    self.my_hp_bar_fill.get_height()
                )
            )

    def update(self):
        self.bg_time += 0.005
        self.bg_y = math.sin(-self.bg_time) * 70

        if self.battle_state == "intro":
            self.intro.update()

            if self.intro.finished:
                self.battle_state = "battle"

        elif self.battle_state == "battle":
            self.kirby.update()
            self.metaknight.update()

            if self.display_hp < self.metaknight.hp:
                self.display_hp = min(
                    self.display_hp + self.hp_fill_speed,
                    self.metaknight.hp
                )
            elif self.display_hp > self.metaknight.hp:
                self.display_hp = self.metaknight.hp

        self.anim_timer += 1
        if self.anim_timer >= 6:
            self.anim_timer = 0
            self.anim_index = (self.anim_index + 1) % len(self.anim_frames)


        if self.fade_alpha > 0:
            self.fade_alpha -= 15
            if self.fade_alpha < 0:
                self.fade_alpha = 0

    def draw(self, screen):
        screen.blit(self.bg, (0, self.bg_y-370))

        screen.blit(self.ground, (0, 0))

        screen.blit(self.anim_frames[self.anim_index], (0, 0))

        if self.battle_state == "intro":
            self.intro.draw(screen)

        elif self.battle_state == "battle":
            self.metaknight.draw(screen)
            self.kirby.draw(screen)

            self.draw_hp_bar(screen)
        self.draw_my_hp_bar(screen)

        if self.fade_alpha > 0:
            self.fade_surface.set_alpha(self.fade_alpha)
            screen.blit(self.fade_surface, (0, 0))
