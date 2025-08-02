from pygame.time import get_ticks

class Temporizador:
    def __init__(self, duration, repeated = False, fun = None):
        self.repeated = repeated
        self.fun = fun
        self.duration = duration

        self.start_time = 0
        self.active = False
    
    def activated(self):
        self.active = True
        self.start_time = get_ticks()

    def deactivated(self):
        self.active = False
        self.start_time = 0
    
    def update(self):
        current_time = get_ticks()
        if current_time - self.start_time >= self.duration and self.active:
            if self.fun and self.start_time != 0:
                self.fun()
            self.deactivated()
            if self.repeated:
                self.activated()