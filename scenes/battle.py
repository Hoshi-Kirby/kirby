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
        self.hp_bar_timer = 0
        self.hp_bar_duration = 69

    def handle_event(self, event):
        if self.battle_state == "battle":
            self.kirby.handle_event(event)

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
            self.kirby.draw(screen)
            self.metaknight.draw(screen)

        if self.fade_alpha > 0:
            self.fade_surface.set_alpha(self.fade_alpha)
            screen.blit(self.fade_surface, (0, 0))
