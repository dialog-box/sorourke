from constipation import *
import pygame

bend = pygame.image.load("coke/bend.png")
bend = pygame.transform.scale(bend, (TILE_BIGNESS, TILE_BIGNESS))
head = pygame.image.load("coke/head.png")
head = pygame.transform.scale(head, (TILE_BIGNESS, TILE_BIGNESS))
tail = pygame.image.load("coke/tail.png")
tail = pygame.transform.scale(tail, (TILE_BIGNESS, TILE_BIGNESS))
segment = pygame.image.load("coke/segment.png")
segment = pygame.transform.scale(segment, (TILE_BIGNESS, TILE_BIGNESS))
class Sega:
    def __init__(self, x,y,d):
        self.x = x
        self.y = y
        self.d = d

    def draw(self, screen):
        screen.fill((84, 133, 97), (self.x-TILE_BIGNESS//2, self.y-TILE_BIGNESS//2, TILE_BIGNESS,TILE_BIGNESS))

    def get_next_pos(self):
        dx,dy = self.d
        x = self.x + dx * TILE_BIGNESS
        y = self.y + dy * TILE_BIGNESS
        return Sega(x,y,self.d)

class Snek:
    def __init__(self, x, y, d, l):
        self.segments = [Sega(x,y,d)]
        for i in range(l - 1):
            prev = self.segments[-1]
            next = prev.get_next_pos()
            self.segments.append(next)


    def draw(self,screen):
        for i, seg in enumerate(self.segments):
            sprite = None
            d1 = seg.d
            if i == 0:
                sprite = tail
            elif i == len(self.segments)-1:
                sprite = head
            else:
                d2 = self.segments[i -1 ].d
                if d1 == d2:
                    sprite = segment
                else:
                    sprite = bend
                    if (d1 == RIGHT and d2 == DOWN or
                        d1 == UP and d2 == RIGHT or
                        d1 == LEFT and d2 == UP or
                        d1 == DOWN and d2 == LEFT):
                        sprite = pygame.transform.rotate(sprite, 90)


            if d1 == DOWN:
                sprite = pygame.transform.rotate(sprite, -90)
            elif d1 == UP:
                sprite = pygame.transform.rotate(sprite,90)
            elif d1 == LEFT:
                sprite = pygame.transform.rotate(sprite, 180)

            screen. blit(sprite, sprite.get_rect(center =(seg.x,seg.y)))

