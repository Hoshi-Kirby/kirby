import pygame,math
from scenes.battle import BattleScene


class TitleScene:
    def __init__(self, engine):
        pygame.init()
        pygame.mixer.init()
        self.engine = engine
        self.font = pygame.font.Font(None, 80)

        self.bg = pygame.image.load("assets/images/title.png")
        w, h = self.bg.get_size()
        self.bg = pygame.transform.scale_by(self.bg, 3)
        self.engine.screen = pygame.display.set_mode((w * 3, h * 3))

        self.time = 0
        self.start_g_img = pygame.image.load("assets/images/start_g.png").convert_alpha()
        self.start_g_img = pygame.transform.scale_by(self.start_g_img, 3)
        self.start_img = pygame.image.load("assets/images/start.png").convert_alpha()
        self.start_img = pygame.transform.scale_by(self.start_img, 3)

        self.sword_img = pygame.image.load("assets/images/title_sword.png")
        self.sword_img = pygame.transform.scale_by(self.sword_img, 3)

        self.is_fading_out = False
        self.fade_alpha = 0
        self.start_timer=0
        self.fade_surface = pygame.Surface((w * 3, h * 3))
        self.fade_surface.fill((255, 255, 255))

        pygame.mixer.music.load("assets/bgm/title.ogg")
        pygame.mixer.music.play()
        self.start_se = pygame.mixer.Sound("assets/se/start.wav")


    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.is_fading_out = True
                self.start_se.play()

    def update(self):
        self.time += 1

        alpha = int(max(0,min(255,math.sin(self.time * 2*math.pi/28) * 300+200)))
        self.start_img.set_alpha(alpha)

        self.sword_x = math.sin(self.time * 2*math.pi/14.5) * 8

        if self.is_fading_out:
            alpha = int(255/2+255/2*math.cos(self.start_timer * 2*math.pi/10))
            self.start_g_img.set_alpha(alpha)
            self.start_img.set_alpha(alpha)
            self.start_timer += 1
            if self.start_timer>20:
                self.fade_alpha += 15
                if self.fade_alpha >= 255:
                    self.fade_alpha = 255
                    self.engine.change_scene(BattleScene(self.engine))

    def draw(self, screen):
        screen.blit(self.bg, (0, 0))
        screen.blit(self.start_g_img, (0, 0))
        screen.blit(self.start_img, (0, 0))
        screen.blit(self.sword_img, (self.sword_x, 0))

        if self.is_fading_out:
            self.fade_surface.set_alpha(self.fade_alpha)
            screen.blit(self.fade_surface, (0, 0))
