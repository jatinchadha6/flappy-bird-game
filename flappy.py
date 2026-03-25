import pygame
import sys
import random

pygame.init()

# Screen
WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

# Colors
WHITE = (255,255,255)
BLACK = (0,0,0)
SKY = (135,206,235)
GREEN = (0,200,0)

font = pygame.font.SysFont("Arial",28)
big_font = pygame.font.SysFont("Arial",40)

# Bird
bird_x = 80
bird_y = 250
velocity = 0
gravity = 0.5
jump = -8

# Pipes
pipe_width = 60
pipe_gap = 150
pipe_speed = 3
pipes = []

score = 0
username = ""
input_active = True
game_over = False


# -------- DRAW BIRD (NEW) ----------
def draw_bird(x,y):
    pygame.draw.ellipse(screen,(255,255,0),(x,y,34,24))
    pygame.draw.ellipse(screen,(255,200,0),(x+8,y+8,18,10))
    pygame.draw.circle(screen,(255,255,255),(x+24,y+8),4)
    pygame.draw.circle(screen,(0,0,0),(x+24,y+8),2)

    pygame.draw.polygon(
        screen,
        (255,150,0),
        [(x+34,y+10),(x+44,y+14),(x+34,y+18)]
    )


def create_pipe():
    height = random.randint(100,400)
    top = pygame.Rect(WIDTH,0,pipe_width,height)
    bottom = pygame.Rect(WIDTH,height+pipe_gap,pipe_width,HEIGHT)
    return [top,bottom,False]


def move_pipes():
    for pipe in pipes:
        pipe[0].x -= pipe_speed
        pipe[1].x -= pipe_speed


def draw_pipes():
    for pipe in pipes:
        pygame.draw.rect(screen,GREEN,pipe[0])
        pygame.draw.rect(screen,GREEN,pipe[1])


def check_collision():
    bird_rect = pygame.Rect(bird_x,bird_y,34,24)

    for pipe in pipes:
        if bird_rect.colliderect(pipe[0]) or bird_rect.colliderect(pipe[1]):
            return True

    if bird_y <=0 or bird_y >= HEIGHT:
        return True

    return False


def reset():
    global bird_y,velocity,pipes,score,game_over
    bird_y = 250
    velocity = 0
    pipes = []
    score = 0
    game_over = False


spawn_timer = 0

while True:
    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if input_active:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and username != "":
                    input_active = False
                elif event.key == pygame.K_BACKSPACE:
                    username = username[:-1]
                else:
                    if len(username) < 12:
                        username += event.unicode
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if game_over:
                        reset()
                    else:
                        velocity = jump

    screen.fill(SKY)

    # -------- LOGIN SCREEN --------
    if input_active:

        text = big_font.render("Enter Name",True,BLACK)
        screen.blit(text,(110,200))

        name = font.render(username,True,BLACK)
        screen.blit(name,(150,260))

        pygame.display.update()
        continue


    # -------- GAME LOGIC ----------
    if not game_over:

        velocity += gravity
        bird_y += velocity

        spawn_timer += 1
        if spawn_timer > 90:
            pipes.append(create_pipe())
            spawn_timer = 0

        move_pipes()

        # SCORE FIXED
        for pipe in pipes:
            if pipe[0].x + pipe_width < bird_x and not pipe[2]:
                score += 1
                pipe[2] = True

        if check_collision():
            game_over = True


    # DRAW
    draw_bird(bird_x,bird_y)
    draw_pipes()

    score_text = font.render(f"{username} : {score}",True,BLACK)
    screen.blit(score_text,(10,10))

    if game_over:
        over = big_font.render("Game Over",True,BLACK)
        screen.blit(over,(120,250))

        restart = font.render("Press SPACE",True,BLACK)
        screen.blit(restart,(130,300))

    pygame.display.update()