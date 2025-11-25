import arcade
from settings import *
from animate import Animate
import time

class Zombie(Animate):
    def __init__(self, picture, health, row, center_y, window):
        super().__init__(picture, 0.8)
        self.health = health
        self.row = row
        self.set_position(SCREEN_WIDTH, center_y)
        self.change_x = 0.2
        self.eating = False
        self.window = window
        self.attack = time.time()


    def update(self):
        if self.eating==False:
            self.center_x -= self.change_x
        if self.health<=0:
            self.kill()
            self.window.double_dead+=1
        self.eating = False
        food = arcade.check_for_collision_with_list(self, self.window.plants)
        for plant in food:
            if self.row == plant.row:
                self.eating = True
                if time.time() - self.attack > 0.5:
                    plant.hp-=ZOMBIE_DAMAGE
                    self.attack=time.time()
                    print(self.eating)
                print(plant.hp)

        if self.center_x<=LAWN_LEFT:
            self.window.game=False




class OrdinaryZombie(Zombie):
    def __init__(self, center_y, row, window):
        super().__init__("zombies/OrdinaryZombie/Zombie_0.png", ZOMBIE_HP, row, center_y, window)

        for i in range(22):
            self.append_texture(arcade.load_texture(f"zombies/OrdinaryZombie/Zombie_{i}.png"))

class ConeheadZombie(Zombie):
    def __init__(self, center_y, row, window):
        super().__init__("zombies/ConeheadZombie/ConeheadZombie_0.png", ZOMBIE_HP, row, center_y, window)

        for i in range(21):
            self.append_texture(arcade.load_texture(f"zombies/ConeheadZombie/ConeheadZombie_{i}.png"))

class BucketheadZombie(Zombie):
    def __init__(self, center_y, row, window):
        super().__init__("zombies/BucketheadZombie/BucketheadZombie_0.png", ZOMBIE_HP, row, center_y, window)

        for i in range(15):
            self.append_texture(arcade.load_texture(f"zombies/BucketheadZombie/BucketheadZombie_{i}.png"))