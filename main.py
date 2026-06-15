from pygame import *

win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load("background.jpg"), (win_width, win_height))

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (55, 55))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def control(self):
        keys = key.get_pressed()
        if keys [K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys [K_RIGHT] and self.rect.x < 620:
            self.rect.x += self.speed
        if keys [K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys [K_DOWN] and self.rect.y < 420:
            self.rect.y += self.speed

class Enemy(GameSprite):
    direction = "left"
    def move(self):
        if self.rect.x <= 475:
            self.direction = "right"
        if self.rect.x >= 625:
            self.direction = "left"

        if self.direction == "left":
            self.rect.x -= self.speed
        if self.direction == "right":
            self.rect.x += self.speed

class Maze(sprite.Sprite):
    def __init__(self, red, green, blue, maze_x, maze_y, maze_width, maze_height):
        super().__init__()
        self.red = red
        self.green = green
        self.blue = blue
        self.width = maze_width 
        self.height = maze_height
        self.image = Surface((self.width, self.height))
        self.image.fill((self.red, self.green, self.blue))
        self.rect = self.image.get_rect()
        self.rect.x = maze_x
        self.rect.y = maze_y
    
    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

player = Player("player.png", 5, 420, 4)
enemy = Enemy("enemy.png", 620, 280, 2)
goal = GameSprite("gold.png", 580, 420, 0)

m1 = Maze(42, 247, 27, 100, 20, 450, 10)
m2 = Maze(42, 247, 27, 100, 480, 370, 10)
m3 = Maze(42, 247, 27, 100, 20, 10, 380)
m4 = Maze(42, 247, 27, 220, 120, 10, 360)
m5 = Maze(42, 247, 27, 340, 20, 10, 380)
m6 = Maze(42, 247, 27, 460, 120, 10, 360)

font.init()
font = font.Font(None, 70)
win = font.render('YOU WIN !', True, (225, 215, 0))
lose = font.render('YOU LOSE !', True, (180, 0, 0))

game = True
finish = False
clock = time.Clock()
FPS = 60

mixer.init()
mixer.music.load()
mixer.music.play()

enemy = mixer.Sound()
goal = mixer.Sound()


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.blit(background, (0, 0))
        player.control()
        enemy.move()

        player.reset()
        enemy.reset()
        goal.reset()

        m1.draw()
        m2.draw()
        m3.draw()
        m4.draw()
        m5.draw()
        m6.draw()

        if (sprite.collide_rect(player, enemy) 
            or sprite.collide_rect(player, m1) 
            or sprite.collide_rect(player, m2) 
            or sprite.collide_rect(player, m3) 
            or sprite.collide_rect(player, m4)
            or sprite.collide_rect(player, m5)
            or sprite.collide_rect(player, m6)):
            enemy.play()
            finish = True
            window.blit(lose, (200, 200))


        
        if sprite.collide_rect(player, goal):
            goal.play()
            finish = True
            window.blit(win, (200, 200))



    display.update()
    clock.tick(FPS)