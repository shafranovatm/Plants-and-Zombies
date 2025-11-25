import arcade
import time
from settings import *
from plants import Sunflower, Nut, Wood, PeaShooter
from zombie import OrdinaryZombie, ConeheadZombie, BucketheadZombie
import random


def lawn_x(x):
    right_x = 233 + CELL_WIDTH
    column = 1
    while right_x <= x:
        right_x += CELL_WIDTH
        column += 1
    center_x = right_x - CELL_WIDTH / 2
    return center_x, column


def lawn_y(y):
    bottom_y = 35 + CELL_HEIGHT
    row = 1
    while bottom_y <= y:
        bottom_y += CELL_HEIGHT
        row += 1
    center_y = bottom_y - CELL_HEIGHT / 2
    return center_y, row


class Game(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        # textures
        self.bg = arcade.load_texture("textures/background.jpg")
        self.menu = arcade.load_texture("textures/menu_vertical.png")
        self.saver = arcade.load_texture("textures/screensaver.jpg")
        self.end = arcade.load_texture("textures/end.png")
        # sprite lists
        self.plants = arcade.SpriteList()
        self.spawn_suns = arcade.SpriteList()
        self.spawn_peas = arcade.SpriteList()
        self.zombie_list = arcade.SpriteList()
        # fields
        self.double_dead = 0
        self.game = True
        self.seed = None
        self.lawns = []
        self.suns = 300
        self.game_state = GAME_STATE_INTRO
        self.zombie_spawn_time = time.time()
        self.zombie_spawn = ZOMBIE_SPAWN
        # sounds
        self.sun_spawn_sound = arcade.load_sound("sounds/sunspawn.mp3")

    def setup(self):
        pass

    def update(self, delta_time):
        if self.game:
            self.plants.update()
            self.plants.update_animation()
            self.spawn_peas.update()

            self.zombie_list.update()
            self.zombie_list.update_animation()
            if self.double_dead % 5==0 and self.double_dead>0:
                self.zombie_spawn-=0.0001

            if time.time() - self.zombie_spawn_time > self.zombie_spawn:
                zombie_type = random.randint(1, 3)
                center_y, row = lawn_y(random.randint(30, 500))
                if zombie_type == 1:
                    self.zombie_list.append(OrdinaryZombie(center_y, row, self))
                elif zombie_type == 2:
                    self.zombie_list.append(ConeheadZombie(center_y, row, self))
                elif zombie_type == 3:
                    self.zombie_list.append(BucketheadZombie(center_y, row, self))

                self.zombie_spawn_time = time.time()



    def on_draw(self):
        if self.game_state == GAME_STATE_INTRO:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.saver)
            arcade.draw_text("Press SPACE to start", 730, 75, (138, 43, 226), 17)
        else:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.bg)
            arcade.draw_texture_rectangle(67, SCREEN_HEIGHT / 2, 134, SCREEN_HEIGHT, self.menu)
            arcade.draw_text(f"Zombies killed: {self.double_dead}", 730, 570, (0, 118, 12), 17)
            self.plants.draw()
            self.spawn_suns.draw()
            self.spawn_peas.draw()
            self.zombie_list.draw()
            arcade.draw_text(f"{self.suns}", 12, 495, (0, 128, 0), 30)
            if self.seed is not None:
                self.seed.draw()

        if not self.game:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.end)

    def on_key_press(self, symbol: int, modifiers: int):
        if self.game_state == GAME_STATE_INTRO:
            if symbol == arcade.key.SPACE:
                self.game_state = GAME_STATE_PLAYING

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int):
        print(x, y)
        if 19 <= x <= 111:
            if 26 <= y <= 132:
                self.seed = Wood(self)
                print("wood")
            elif 132 <= y <= 251:
                self.seed = Nut(self)
                print("nut")
            elif 251 <= y <= 365:
                self.seed = PeaShooter(self)
                # print("peashooter")
            elif 365 <= y <= 478:
                self.seed = Sunflower(self)

        for sun in self.spawn_suns:
            if sun.left <= x <= sun.right and sun.bottom <= y <= sun.top:
                sun.kill()
                self.suns += 25

        if self.seed is not None:
            self.seed.center_y = y
            self.seed.center_x = x
            self.seed.alpha = 150

    def on_mouse_motion(self, x: int, y: int, dx: int, dy: int):
        if self.seed is not None:
            self.seed.center_y = y
            self.seed.center_x = x

    def on_mouse_release(self, x: int, y: int, button: int, modifiers: int):
        if 233 < x < 943 and 35 < y < 510 and self.seed is not None:
            center_x, column = lawn_x(x)
            center_y, row = lawn_y(y)
            if (row, column) in self.lawns or self.seed.cost > self.suns:
                self.seed = None
                return
            self.seed.planting(center_x, center_y, row, column)
            self.lawns.append((row, column))
            print(self.lawns)
            self.seed.alpha = 255
            self.plants.append(self.seed)
            self.suns -= self.seed.cost
            self.seed = None
        else:
            self.seed = None


window = Game(SCREEN_WIDTH, SCREEN_HEIGHT, TITLE)
window.setup()
arcade.run()
