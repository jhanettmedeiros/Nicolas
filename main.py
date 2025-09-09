#pgzero
import random
import time

WIDTH = 600
HEIGHT = 300
TITLE = "Jogo do Nicolas"
FPS = 60

# Objetos
char = Actor('carU', (90, 255))
background = Actor("road", (WIDTH/2, HEIGHT/2))
enemy = Actor('bar', (500, 255))
b1 = Actor('bar', (250, 217))
b3 = Actor('bar', (130, 130))
chegada = Actor('finish', (550, 150))

# Variáveis de jogo
start_time = 0
current_time = 0
record = 17.0
game_over = False

# Estado das teclas
keys_down = {
    "left": False,
    "right": False,
    "up": False,
    "down": False
}

def draw():
    if not game_over:
        background.draw()
        char.draw()
        enemy.draw()
        b1.draw()
        b3.draw()
        chegada.draw()
        screen.draw.text("Tempo: " + str(round(current_time, 2)) + "s",
                         center=(100, 20), color="black", fontsize=20)
        screen.draw.text("Recorde: " + str(round(record, 2)) + "s",
                         center=(420, 20), color="black", fontsize=20)
    else:
        screen.clear()
        screen.draw.text("Você venceu!",
                         center=(WIDTH/2, HEIGHT/2 - 20), color="green", fontsize=40)
        screen.draw.text("Seu tempo: " + str(round(current_time, 2)) + "s",
                         center=(WIDTH/2, HEIGHT/2 + 20), color="black", fontsize=30)
        screen.draw.text("Pressione ENTER para jogar novamente",
                         center=(WIDTH/2, HEIGHT/2 + 70), color="blue", fontsize=25)

def tick():
    global current_time, start_time, game_over, record
    
    if game_over:
        return

    if start_time == 0:
        start_time = time.time()
    
    current_time = time.time() - start_time

    # Movimento contínuo do personagem
    if keys_down["left"] and char.x > 20:
        char.x -= 5
    if keys_down["right"] and char.x < WIDTH - 20:
        char.x += 5
    if keys_down["up"] and char.y > 20:
        char.y -= 5
    if keys_down["down"] and char.y < HEIGHT - 20:
        char.y += 5

    # Movimento do inimigo
    enemy.x -= 3
    if enemy.x < 0:
        enemy.x = WIDTH
        enemy.y = random.randint(100, 250)

    # Colisões
    if char.colliderect(b1) or char.colliderect(b3) or char.colliderect(enemy):
        char.pos = (90, 255)
        start_time = time.time()
    
    # Chegada
    if char.colliderect(chegada):
        game_over = True
        if current_time < record:
            record = current_time

# Agenda o tick para rodar FPS vezes por segundo
clock.schedule_interval(tick, 1.0 / FPS)

def on_key_down(key):
    global game_over, start_time, current_time

    if key == keys.LEFT:
        keys_down["left"] = True
    elif key == keys.RIGHT:
        keys_down["right"] = True
    elif key == keys.UP:
        keys_down["up"] = True
    elif key == keys.DOWN:
        keys_down["down"] = True
    elif game_over and key == keys.RETURN:
        # Reinicia o jogo
        game_over = False
        char.pos = (90, 255)
        enemy.pos = (500, 255)
        start_time = 0
        current_time = 0

def on_key_up(key):
    if key == keys.LEFT:
        keys_down["left"] = False
    elif key == keys.RIGHT:
        keys_down["right"] = False
    elif key == keys.UP:
        keys_down["up"] = False
    elif key == keys.DOWN:
        keys_down["down"] = False
