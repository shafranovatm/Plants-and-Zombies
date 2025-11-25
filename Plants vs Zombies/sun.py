import arcade
import time



class Sun(arcade.Sprite):
    def __init__(self, center_x, center_y):
        super().__init__("items/sun.png", 0.1)
        self.center_x=center_x
        self.center_y=center_y
        self.sun_spawn_time = time.time()

    def update(self):
        self.angle += 0.5

        if time.time()-self.sun_spawn_time >= 3:
            self.kill()

