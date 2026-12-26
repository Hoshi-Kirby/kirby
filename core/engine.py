import pygame

class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        self.clock = pygame.time.Clock()
        self.scene = None

    def change_scene(self, scene):
        self.scene = scene

    def run(self):
        while True:
            # イベント
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if self.scene:
                    self.scene.handle_event(event)

            if self.scene:
                self.scene.update()

            if self.scene:
                self.scene.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(60)
