import random

import pygame
from constipation import *
from snek import *

pygame.font.init()
screen = pygame.display.set_mode((SW, SH))
clock = pygame.time.Clock()
font = pygame.font.Font("Minecraftia-Regular.ttf", TILE_BIGNESS)
GOT = font.render("Snake died.", False, "white")
PT = font.render( "Game paused", False, "white")
Board = pygame.Surface((SW,SH))
Board.fill((16, 230, 34))



#color fill or checkerboard
for R in range(NOR):
    for C in range(NOC):
        Tile = pygame.Rect((C + 1) * TILE_BIGNESS, (R +1) * TILE_BIGNESS, TILE_BIGNESS, TILE_BIGNESS)
        if (R + C)%2 == 0:
            Board.fill((230, 205, 16), Tile)
        else:
            Board.fill((128, 116, 25), Tile)

def random_tile():
    c = random.randint(1,NOC)
    r = random.randint(1,NOR)
    x = c * TILE_BIGNESS + TILE_BIGNESS/2
    y = r * TILE_BIGNESS + TILE_BIGNESS/2
    return x, y

#game objects / global variables
bob = Snek(TILE_BIGNESS * 1.5,TILE_BIGNESS * 1.5, RIGHT, LL)
appleX,appleY = random_tile()
apple_image = pygame.image.load("coke/cookie.png")
apple_image = pygame.transform.scale(apple_image, (TILE_BIGNESS, TILE_BIGNESS))
score = 0
ST = font.render(str(score), False, "sienna")
dead = False
timewarp = True
HEAD = RIGHT
running = True

# runtime / main game loop
while running:
    clock.tick(FPS)
    head = bob.segments[-1]

    # THE CONTROLS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if not timewarp:
                if event.key == pygame.K_LEFT and head.d != RIGHT:
                    HEAD = LEFT
                if event.key == pygame.K_RIGHT and head.d != LEFT:
                    HEAD = RIGHT
                if event.key == pygame.K_DOWN and head.d != UP:
                    HEAD = DOWN
                if event.key == pygame.K_UP and  head.d != DOWN:
                    HEAD = UP
            if event.key == pygame.K_SPACE:
                timewarp = not timewarp
            # reset
            if event.key == pygame.K_r:
                dead = False
                timewarp = True
                bob = Snek(TILE_BIGNESS * 1.5, TILE_BIGNESS * 1.5, RIGHT, LL)
                head = bob.segments[-1]
                HEAD = RIGHT
                appleX, appleY = random_tile()
                score = 0
                ST = font.render(str(score), False, "sienna")

    # game brain
    head.d = HEAD
    forward = head.get_next_pos()

    if (forward.x > (NOC + 1) * TILE_BIGNESS or forward.x < TILE_BIGNESS or
        forward.y > (NOR + 1) * TILE_BIGNESS or forward.y < TILE_BIGNESS or
        any(seg.x == forward.x and seg.y == forward.y for seg in bob.segments)):
        dead = True

    # THE ACTUAL GAMEPLAY
    if not (dead or timewarp):
        bob.segments.append(forward)
        if forward.x == appleX and forward.y == appleY:
            appleX, appleY = random_tile()
            score += 1
            ST = font.render(str(score), False, "sienna")
        else:
            bob.segments.pop(0)


    # vvv GRAPHICS vvv #
    screen.blit(Board, (0, 0))
    bob.draw(screen)
    screen.blit(apple_image, apple_image.get_rect(center = (appleX, appleY) ))
    if dead:
        screen.blit(GOT, GOT.get_rect(center = (SW/2, SH/2)))
    elif timewarp:
        screen.blit(PT, PT.get_rect(center=(SW / 2, SH / 2)))
    screen.blit(ST, ST.get_rect(center=(SW / 2, TILE_BIGNESS / 2)))
    pygame.display.flip()
    # ^^^ GRAPHICS ^^^ #