class Animation:
    def __init__(self, images, pattern, loop=True, offset=(0, 0)):
        self.images = images
        self.pattern = pattern
        self.loop = loop
        self.offset = offset

        self.index = 0
        self.timer = 0
        self.finished = True

    def reset(self):
        self.index = 0
        self.timer = 0
        self.finished = False

    def update(self):
        if self.finished:
            return

        self.timer += 1

        image_index, duration = self.pattern[self.index]

        if self.timer >= duration:
            self.timer = 0
            self.index += 1

            if self.index >= len(self.pattern):
                if self.loop:
                    self.index = 0
                else:
                    self.index = len(self.pattern) - 1
                    self.finished = True

    def get_image(self):
        image_index, duration = self.pattern[self.index]
        return self.images[image_index]