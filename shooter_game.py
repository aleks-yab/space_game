# ¡Crea tu propio juego de disparos!
from pygame import *
from random import *
from time import sleep
from time import time as timer

window = display.set_mode((700, 500))
display.set_caption('Spaceship Game')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))

monsters = sprite.Group()
meteoros = sprite.Group()
bullets = sprite.Group()
lost = 0
lost_1 = 0
win_1 = 0
fires = 0
real_time = True
clock = time.Clock()
FPS = 60

font.init()
font = font.SysFont('Arial', 40)
win = font.render('YOU WON!', True, (255, 255, 0))
lose = font.render('YOU LOST!', True, (255, 0, 0))

# clase padre para otros objetos
class GameSprite(sprite.Sprite):
    # constructor de clase
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        # llamamos al constructor de la clase (Sprite):
        sprite.Sprite.__init__(self)

        # cada objeto debe almacenar una propiedad image
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        # cada objeto debe almacenar la propiedad rect en la cual está inscritoº
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    # método que dibuja al personaje en la ventana
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

# clase del jugador principal
class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= 5
        if keys_pressed[K_RIGHT] and self.rect.x < 600:
            self.rect.x += 5

    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        n_a_1 = randint(36, 550)
        n_a_2 = randint(1, 3)
        self.rect.y += self.speed
        global lost

        if self.rect.y > 500:
            self.rect.y = -8
            self.rect.x = n_a_1
            self.speed = n_a_2
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

Rocket = Player(("rocket.png"), 35, 410, 70, 95, 5)
for i in range(3):
    n_a_1 = randint(36, 550)
    n_a_2 = randint(1, 3)
    monster = Enemy(("ufo.png"), n_a_1, 100, 80, 60, n_a_2)
    monsters.add(monster)

for i in range(2):
    n_a_1 = randint(36, 550)
    n_a_2 = randint(1, 3)
    meteoro = Enemy(("meteoro.png"), n_a_1, 100, 80, 60, n_a_2)
    meteoros.add(meteoro)

start_time = timer()
game = True
finish = False
while game:
    if finish != True:
        win_2 = font.render('Cчeт: ' + str(lost_1), True, (255, 255, 255))
        lose_2 = font.render('Пропущено: ' + str(lost), True, (255, 255, 255))
        n_a_1 = randint(36, 550)
        n_a_2 = randint(1, 3)
        window.blit(background,(0,0))
        Rocket.reset()
        Rocket.update()
        monsters.update()
        monsters.draw(window)
        bullets.update()
        bullets.draw(window)
        meteoros.update()
        meteoros.draw(window)

        if sprite.spritecollide(Rocket, monsters, False):
            finish = True
            window.blit(lose, (300, 200))        

        if win_1 == 5:
            sleep(2)
            finish = True
            window.blit(win, (265, 225))

        if lost >= 10:
            finish = True
            window.blit(lose, (265, 225))

    for e in event.get():
        if e.type == QUIT:
            mixer.init()
            mixer.music.load('space.ogg')
            mixer.music.play()
            kick.play()
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if fires < 5 and real_time == True:
                    fires += 1
                    mixer.init()
                    mixer.music.load('fire.ogg')
                    mixer.music.play()        
                    Rocket.fire()

                if fires >= 5 and real_time == True:
                    start_time = timer()
                    real_time = False

    collides = sprite.groupcollide(monsters, bullets, True, True)
    for c in collides:
        lost_1 += 1
        win_1 += 1
        monster = Enemy(("ufo.png"), n_a_1, 100, 80, 60, n_a_2)
        monsters.add(monster)

    if sprite.spritecollide(Rocket, monsters, False):
        finish = True
        window.blit(lose, (300, 200))        

    if sprite.spritecollide(Rocket, meteoros, False):
        finish = True
        window.blit(lose, (300, 200))
    
    if  win_1 == 5:
        sleep(2)
        finish = True
        window.blit(win, (265, 225))
    
    if real_time == False:
        end_time = timer()
        if end_time - start_time >= 3:
            fires = 0
            real_time = True
        else:
            recharge = font.render('Espera, recargando...', True, (255, 0, 0))
            window.blit(recharge, (220, 430)) 

    window.blit(win_2, (10, 10))
    window.blit(lose_2, (10, 46))

    clock.tick(FPS)
    display.update()