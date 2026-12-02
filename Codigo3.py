import pgzrun
from random import randint
from pgzero.actor import Actor
import random
from pygame import Rect


"""Gerald estudio ingenieria consiguiendo un postdoctorado lo que le dio 
fama en la ciudad y por esa fama nos contratan para trabajos de conectar 
sistemas pero no son cualquier tipo de trabajo ya que si no lo haces bien explota"""

level = 1

WIDTH = 1000
HEIGHT = 500
CLICK_RADIUS = 20
NUM_BATERIAS = 10 * level
BATTERY_SPEED = 2
VOLUME_NUM = float(input("¿Que volumen quieres? se recomienda 0.2: "))
print("iniciando juego...")

dots = []
battery_directions = []
lines = []
next_dot = 0
message = ""
time = 40 + (level * 5.0)
game_over = False
messageOver = ""
gameover_msg = ""
win = False
draw_over = False
draw_winner = False
sounds.electrico.set_volume(VOLUME_NUM)
sounds.low_battery.set_volume(VOLUME_NUM)   
sounds.electrico.play(-1)

boton_reset1 = Rect((WIDTH // 2 - 300, 400), (300, 50))
boton_reset2 = Rect((WIDTH // 2 - 100, 400), (300, 50))
boton_next = Rect((WIDTH // 2 - -50, 400), (300, 50))

fondo = Actor('cables')

def OverMSG():
 global gameover_msg

 rollOver = random.randint(1, 6)

 if rollOver == 1:
     gameover_msg = "Eres un NOOB"
 elif rollOver == 2:
     gameover_msg = "La luz que brilla el doble de intenso dura la mitad de tiempo"
 elif rollOver == 3:
     gameover_msg = "Estuviste cerca...pero no fue suficiente"
 elif rollOver == 4:
     gameover_msg = "oH RAYOS ERES UN PERDEDOR"
 elif rollOver == 5:
     gameover_msg = "Está bien sentirse enojado, pero el juego es para divertirse"
 else:
     gameover_msg = "Vaya, creo que eso fue doloroso"


   

rollWin = random.randint(1, 6)

if rollWin == 1:
       winner_msg = "Que Pro"
elif rollWin == 2:
       winner_msg = "Muy bien logrado, has vencido"
elif rollWin == 3:
       winner_msg = "De intento en intento lograste la victoria"
elif rollWin == 4:
       winner_msg = "oH RAYOS ERES UN EXITOSO"
elif rollWin == 5:
       winner_msg = "El trabajo y ezfuerzo siempre traen meritos"
else:
       winner_msg = "Vaya, creo que eso fue reconfortante"


for dot in range(NUM_BATERIAS):
    actor = Actor("bateria")
    actor.visible = True
    fondo = Actor('cables')
    fondo.visible = True
    actor.pos = randint(20, WIDTH - 20), randint(20, HEIGHT - 20)
    dots.append(actor)
    battery_directions.append([
    random.choice((-1, 1)),
    random.choice((-1, 1)),
])

def spawn_battery():
    global dots, battery_directions
    dots = []
    battery_directions = []

    for dot in range(NUM_BATERIAS):
        actor = Actor("bateria")
        actor.visible = True
        fondo = Actor("cables")
        fondo.visible = True
        actor.pos = randint(20, WIDTH - 20), randint(20, HEIGHT - 20)
        dots.append(actor)
        battery_directions.append([
            random.choice((-1, 1)),
            random.choice((-1, 1)),
        ])

def move_batteries():
    for actor, direction in zip(dots, battery_directions):
        actor.x += direction[0] * BATTERY_SPEED
        actor.y += direction[1] * BATTERY_SPEED

        if actor.left <= 0:
            actor.left = 0
            direction[0] = 1
        elif actor.right >= WIDTH:
            actor.right = WIDTH
            direction[0] = -1

        if actor.top <= 0:
            actor.top = 0
            direction[1] = 1
        elif actor.bottom >= HEIGHT:
            actor.bottom = HEIGHT
            direction[1] = -1

def draw():
    fondo.draw()
    screen.draw.text("Time: " + str(time), (WIDTH - 150, 10), fontsize=35, color="White")  # pyright: ignore[reportUndefinedVariable
    screen.draw.text("Nivel: " + str(level), (15, 10), fontsize=35, color="white")
    for line in lines:
      screen.draw.line(dots[line[0]].pos, dots[line[1]].pos, (255, 0, 0))
        

    number = 1
   
    for actor in dots:
        actor.draw()
        screen.draw.text(str(number), (actor.pos[0], actor.pos[1] + 12))
        number += 1

    if message:
      screen.clear()
      color = "Red" if game_over and not win else "Green"
      screen.draw.text(message,center=(WIDTH // 2, HEIGHT // 2),fontsize=150,color=color,)
    if draw_over == True:
            screen.draw.text(
            messageOver,
            center=(WIDTH // 2, HEIGHT // 1.5),
            fontsize=32,
            color="White",
    )    
            screen.draw.rect(boton_reset2, "Yellow") # Borde opcional para que parezca botón
            screen.draw.text("Da click aca para reiniciar", center=boton_reset2.center,fontsize=30, color="Yellow")
    if draw_winner == True:
                screen.draw.text(
                winner_msg,
                center=(WIDTH // 2, HEIGHT // 1.5),
                fontsize=32,
                color="White",
                
        )    
                screen.draw.rect(boton_next, "Green") # Borde opcional para que parezca botón
                screen.draw.text("Da click aca para ir al siguiente nivel", center=boton_next.center,fontsize=25, color="Green")
                screen.draw.rect(boton_reset1, "Yellow") # Borde opcional para que parezca botón
                screen.draw.text("Da click aca para reiniciar", center=boton_reset1.center,fontsize=30, color="Yellow")
    
  
    

   

    
def time_up():
 global time, win
 if time <= 0 or game_over == True or win == True:
    time = float('Nan')
 else:
   time -= 1
   machine_time()


def on_mouse_down(pos):
    global next_dot, lines, message, game_over, draw_winner, win, level

    if draw_over:
     if boton_reset2.collidepoint(pos):
        reset_game()
     return

    if draw_winner:
     if boton_reset1.collidepoint(pos):
        reset_game()
     elif boton_next.collidepoint(pos):
        level += 1
        reset_game()
     return

    if message:
        if message == "Has ganado":
            lines = []
            next_dot = 0
        message = ""

    if next_dot < len(dots):
        actor = dots[next_dot]
        dx = pos[0] - actor.x
        dy = pos[1] - actor.y
        clicked_correct_dot = dx * dx + dy * dy <= CLICK_RADIUS * CLICK_RADIUS
    else:
        clicked_correct_dot = False

    if clicked_correct_dot:
        if next_dot > 0:
            lines.append((next_dot - 1, next_dot))
        next_dot += 1
        if next_dot == len(dots):
            message = "Has ganado"
            draw_winner = True
            win = True
            sounds.electrico.stop()
            sounds.calendar1.play(-1)
            clock.schedule_unique(stop_calendar1Soud, 0.2)
    else:
        if win == True and not game_over:
            print("Good boy!")
        elif game_over == True:
            print("Bad boy!")
        else:
            game_over = True

def update():
    global time, lines, next_dot, message, game_over
    global messageOver, gameover_msg, draw_over

    if level >= 5 and level % 2 == 1:
        move_batteries()

    if time == 0 and not draw_over:
        game_over = True

    if game_over and not draw_over:
        lines = []
        next_dot = 0
        message = "Has Perdido"
        OverMSG()
        messageOver = gameover_msg
        
        sounds.electrico.stop()
        sounds.low_battery.play(-1)
        clock.schedule_unique(stop_batterySoud, 0.3)

        
        draw_over = True
        
        
def stop_batterySoud():
    sounds.low_battery.stop()
def stop_calendar1Soud():
    sounds.calendar1.stop()
def machine_time():
  clock.unschedule(time_up)
  clock.schedule(time_up, 1)

def reset_game():
    global time, lines, next_dot, message, game_over, draw_over, draw_winner, win, NUM_BATERIAS, BATTERY_SPEED
    time = 40 + (level * 5.0)
    NUM_BATERIAS = 10 * level
    BATTERY_SPEED = 2
    clock.unschedule(time_up)
    lines = []
    next_dot = 0
    message = ""
    game_over = False
    draw_over = False
    draw_winner = False
    win = False
    spawn_battery()
    clock.schedule(time_up, 1)
    sounds.low_battery.stop
    sounds.electrico.play(-1)
    
  
    
clock.schedule(time_up, 1)
pgzrun.go()

