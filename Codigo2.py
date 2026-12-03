import pgzrun
from random import randint

WIDTH = 1000
HEIGHT = 500
NUM_COINS = 10
NUM_BOMBS = 3
score = 0
game_over = False

fox = Actor("stealer")
fox.pos = 100, 100
coins = [Actor("coin") for _ in range(NUM_COINS)]
bombs = [Actor("bomba") for _ in range(NUM_BOMBS)]
time = 7
lives = 3



def draw():
    screen.fill("green")
    fox.draw()
    for coin in coins:
        coin.draw()
    for bomb in bombs:
        bomb.draw()
    screen.draw.text("Score: " + str(score), color="black", topleft=(10, 10))
    screen.draw.text("Time: " + str(time), (WIDTH - 150, 10), fontsize=35, color="black") ## mostramos el tiempo en la esquina superior derecha
    screen.draw.text("♥" * lives, center=(WIDTH / 2, HEIGHT - 475), fontsize=35, color="white")

    if game_over:
        screen.fill("pink")
        screen.draw.text("Final Score: " + str(score), topleft=(10, 10), fontsize=60)
    


def place_coin():
    for coin in coins:
        coin.x = randint(20, WIDTH - 20)
        coin.y = randint(20, HEIGHT - 20)
    for bomb in bombs:
            while True:
                bx = randint(20, WIDTH - 20)
                by = randint(20, HEIGHT - 20)
                # Evita que la bomba aparezca encima del zorro al empezar
                if abs(bx - fox.x) > 80 or abs(by - fox.y) > 80:
                    bomb.x = bx
                    bomb.y = by
                    break


def time_up():
    global time
    time -= 1
    machine_time()


def update():
    global score, time, game_over, lives
    if keyboard.left:
        fox.x = fox.x - 5
    elif keyboard.right:
        fox.x = fox.x + 5
    elif keyboard.up:
        fox.y = fox.y - 5
    elif keyboard.down:
        fox.y = fox.y + 5

    fox.x = max(fox.width // 2, min(WIDTH - fox.width // 2, fox.x))
    fox.y = max(fox.height // 2, min(HEIGHT - fox.height // 2, fox.y))

    for coin in coins:
        if fox.colliderect(coin):
            score = score + 1
            time += 1
            coin.x = randint(20, WIDTH - 20)
            coin.y = randint(20, HEIGHT - 20)
        if time == 0:
            game_over = True
    for bomb in bombs:
            if fox.colliderect(bomb):
                lives -= 1
                bomb.x = randint(20, WIDTH - 20)
                bomb.y = randint(20, HEIGHT - 20)
                if lives <= 0:
                    lives = 0
                    game_over = True
def machine_time():
    clock.schedule(time_up, 1)
#EL Ladron se llama Pedro y roba para sacar a su familia de la calle tras quedar en bancarrota por culpa de una estafa


            
    

clock.schedule(time_up, 1)
place_coin()
pgzrun.go()