import arcade
import time
from settings import *
from animate import Animate
from sun import Sun


class Pea(arcade.Sprite):
    def __init__(self, center_x, center_y, window):
        super().__init__("items/bul.png", 0.1)
        self.set_position(center_x, center_y)
        self.change_x = 7
        self.damage = PEASHOOTER_DAMAGE
        self.window = window

    def update(self):
        self.center_x += self.change_x

        if self.center_x > SCREEN_WIDTH:
            self.kill()

        zombies = arcade.check_for_collision_with_list(self, self.window.zombie_list)
        for zombies in zombies:
            zombies.health-=self.damage
            self.kill()


class Plant(Animate):
    def __init__(self, picture, hp, cost, window):
        super().__init__(picture, 0.12)
        self.hp = hp
        self.cost = cost
        self.column = 0
        self.row = 0
        self.window = window

    def update(self):
        if self.hp <= 0:
            self.kill()
            self.window.lawns.remove((self.row, self.column))


    def planting(self, center_x, center_y, row, column):
        self.set_position(center_x, center_y)
        self.row = row
        self.column = column


class Sunflower(Plant):
    def __init__(self, window):
        super().__init__("plants/sun1.png", SUNFLOWER_HP, SUNFLOWER_COST, window)
        self.cost = SUNFLOWER_COST
        self.hp = SUNFLOWER_HP
        self.sun_spawn_time = time.time()
        self.window = window
        self.sun_spawn_sound = arcade.load_sound("sounds/sunspawn.mp3")

        for i in range(1, 3):
            self.append_texture(arcade.load_texture(f"plants/sun{i}.png"))

    def update(self):
        if time.time() - self.sun_spawn_time >= 15:
            new_sun = Sun(self.right, self.top)
            arcade.play_sound(self.sun_spawn_sound)
            self.sun_spawn_time = time.time()
            self.window.spawn_suns.append(new_sun)
        self.window.spawn_suns.update()

        super().update()


class PeaShooter(Plant):
    def __init__(self, window):
        super().__init__("plants/pea1.png", PEASHOOTER_HP, PEASHOOTER_COST, window)
        self.damage = PEASHOOTER_DAMAGE
        self.cost = PEASHOOTER_COST
        self.hp = PEASHOOTER_HP
        self.spawn_pea_time = time.time()
        self.window = window
        self.pea_spawn_sound = arcade.load_sound("sounds/peaspawn.mp3")

        for i in range(1, 4):
            self.append_texture(arcade.load_texture(f"plants/pea{i}.png"))

    def update(self):
        zombie_on_line = False
        for zombie in self.window.zombie_list:
            if zombie.row==self.row:
                zombie_on_line=True
                break

        if time.time() - self.spawn_pea_time >= 2 and zombie_on_line:
            new_pea = Pea(self.right, self.top, self.window)
            arcade.play_sound(self.pea_spawn_sound)
            self.spawn_pea_time = time.time()
            self.window.spawn_peas.append(new_pea)
        self.window.spawn_peas.update()

        super().update()



class Nut(Plant):
    def __init__(self, window):
        super().__init__("plants/nut1.png", NUT_HP, NUT_COST, window)
        self.cost = NUT_COST
        self.hp = NUT_HP
        for i in range(1, 4):
            self.append_texture(arcade.load_texture(f"plants/nut{i}.png"))

    def update(self):
        super().update()



class Wood(Plant):
    def __init__(self, window):
        super().__init__("plants/tree1.png", WOOD_HP, WOOD_COST, window)
        self.damage = WOOD_DAMAGE
        self.cost = WOOD_COST
        self.window = window
        for i in range(1, 4):
            self.append_texture(arcade.load_texture(f"plants/tree{i}.png"))

    def update(self):
        fire_pea = arcade.check_for_collision_with_list(self, self.window.spawn_peas)
        for pea in fire_pea:
            pea.texture = arcade.load_texture("items/firebul.png")
            pea.damage = PEASHOOTER_DAMAGE*2

        super().update()


